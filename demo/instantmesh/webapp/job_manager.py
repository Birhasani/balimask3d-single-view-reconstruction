"""Single-worker asynchronous jobs for the Gradio InstantMesh interface."""

from __future__ import annotations

import json
import logging
import queue
import shutil
import threading
import traceback as traceback_module
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


LOGGER = logging.getLogger(__name__)
ACTIVE_STATES = {
    "queued", "initializing", "generating_multiview", "reconstructing",
    "extracting_mesh", "exporting_texture", "exporting_glb",
    "generating_video", "creating_zip", "copying_outputs",
}
ALL_STATES = ACTIVE_STATES | {"completed", "failed"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _file(path: str | Path, suffix: str, label: str) -> Path:
    candidate = Path(path)
    if candidate.suffix.lower() != suffix:
        raise RuntimeError(f"{label} must use {suffix}: {candidate.name}")
    if not candidate.is_file() or candidate.stat().st_size <= 0:
        raise RuntimeError(f"{label} is missing or empty: {candidate.name}")
    return candidate


def prepare_presentation_files(
    result: tuple[str, list[str], str, str | None, dict[str, Any], str, str],
    request_id: str,
    presentation_root: Path,
) -> dict[str, Any]:
    """Copy completed artifacts to local storage and return simple path values."""

    processed, views, glb, video, _metadata, glb_download, archive = result
    if len(views) != 6:
        raise RuntimeError(f"expected six multiview images, received {len(views)}")
    uuid.UUID(request_id)
    root = Path(presentation_root).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    target_root = (root / request_id).resolve()
    if target_root.parent != root:
        raise RuntimeError("presentation path escaped its root")
    target_root.mkdir(exist_ok=False)

    def copy(source: str | Path, filename: str, suffix: str, label: str) -> str:
        source_path = _file(source, suffix, label)
        target = target_root / filename
        shutil.copy2(source_path, target)
        return str(_file(target, suffix, label))

    local_views = [
        copy(path, f"view_{index:02d}.png", ".png", f"multiview image {index}")
        for index, path in enumerate(views)
    ]
    local_glb = copy(glb, "mesh.glb", ".glb", "GLB")
    if Path(glb_download) != Path(glb):
        _file(glb_download, ".glb", "GLB download")
    return {
        "processed": copy(processed, "processed_input.png", ".png", "processed input"),
        "gallery": local_views,
        "glb": local_glb,
        "video": copy(video, "orbit.mp4", ".mp4", "video") if video else None,
        "glb_download": local_glb,
        "zip_download": copy(archive, "artifacts.zip", ".zip", "ZIP archive"),
        "permanent": {
            "processed": str(Path(processed)),
            "gallery": [str(Path(path)) for path in views],
            "glb": str(Path(glb)),
            "video": str(Path(video)) if video else None,
            "zip": str(Path(archive)),
        },
    }


@dataclass
class JobRecord:
    request_id: str
    model_id: str
    state: str = "queued"
    progress_message: str = "queued"
    created_at: str = field(default_factory=_now)
    started_at: str | None = None
    finished_at: str | None = None
    error: str | None = None
    traceback: str | None = None
    output_paths: dict[str, Any] | None = None


@dataclass(frozen=True)
class JobPayload:
    request_id: str
    arguments: tuple[Any, ...]


class JobManager:
    """Thread-safe job registry backed by exactly one inference worker."""

    def __init__(self, controller: Any, output_root: Path, presentation_root: Path) -> None:
        self.controller = controller
        self.output_root = Path(output_root).expanduser().resolve()
        self.presentation_root = Path(presentation_root).expanduser().resolve()
        self.output_root.mkdir(parents=True, exist_ok=True)
        self._jobs: dict[str, JobRecord] = {}
        self._lock = threading.RLock()
        self._queue: queue.Queue[JobPayload] = queue.Queue()
        self._worker = threading.Thread(target=self._run, name="instantmesh-gpu-worker", daemon=True)
        self._worker.start()

    def submit(self, model_id: str, arguments: tuple[Any, ...], active_id: str | None = None) -> JobRecord:
        if active_id:
            existing = self.get(active_id)
            if existing and existing.state in ACTIVE_STATES:
                LOGGER.info("duplicate active job ignored request_id=%s", active_id)
                return existing
        request_id = str(uuid.uuid4())
        record = JobRecord(request_id=request_id, model_id=model_id)
        with self._lock:
            self._jobs[request_id] = record
            self._persist(record)
        LOGGER.info("job submitted request_id=%s model_id=%s", request_id, model_id)
        self._queue.put(JobPayload(request_id, arguments))
        LOGGER.info("job queued request_id=%s", request_id)
        return record

    def get(self, request_id: str) -> JobRecord | None:
        try:
            request_id = str(uuid.UUID(request_id))
        except (ValueError, TypeError, AttributeError):
            return None
        with self._lock:
            record = self._jobs.get(request_id)
            if record is not None:
                return JobRecord(**asdict(record))
        path = self.output_root / request_id / "status.json"
        if path.is_file():
            try:
                return JobRecord(**json.loads(path.read_text(encoding="utf-8")))
            except (OSError, ValueError, TypeError):
                return None
        return None

    def latest_completed(self) -> JobRecord | None:
        candidates = sorted(
            self.output_root.glob("*/status.json"), key=lambda path: path.stat().st_mtime,
            reverse=True,
        )
        for path in candidates:
            try:
                record = JobRecord(**json.loads(path.read_text(encoding="utf-8")))
            except (OSError, ValueError, TypeError):
                continue
            if record.state == "completed":
                return record
        return None

    def _persist(self, record: JobRecord) -> None:
        directory = self.output_root / record.request_id
        directory.mkdir(parents=True, exist_ok=True)
        target = directory / "status.json"
        temporary = directory / "status.json.tmp"
        temporary.write_text(json.dumps(asdict(record), indent=2, sort_keys=True), encoding="utf-8")
        temporary.replace(target)

    def _transition(self, record: JobRecord, state: str, message: str) -> None:
        if state not in ALL_STATES:
            raise ValueError(f"unsupported job state: {state}")
        with self._lock:
            record.state = state
            record.progress_message = message
            self._persist(record)
        LOGGER.info("job stage request_id=%s state=%s", record.request_id, state)

    def _run(self) -> None:
        while True:
            payload = self._queue.get()
            with self._lock:
                record = self._jobs[payload.request_id]
                record.started_at = _now()
            try:
                self._transition(record, "initializing", "initializing models")
                self._transition(record, "generating_multiview", "generating multiview images")
                LOGGER.info("job started request_id=%s", record.request_id)
                result = self.controller.generate(*payload.arguments)
                for state, message in (
                    ("reconstructing", "generating reconstruction planes"),
                    ("extracting_mesh", "extracting mesh"),
                    ("exporting_texture", "exporting texture"),
                    ("exporting_glb", "exporting GLB"),
                    ("generating_video", "generating rotating video"),
                    ("creating_zip", "creating ZIP"),
                    ("copying_outputs", "copying presentation outputs"),
                ):
                    self._transition(record, state, message)
                outputs = prepare_presentation_files(result, record.request_id, self.presentation_root)
                with self._lock:
                    record.output_paths = outputs
                    record.finished_at = _now()
                self._transition(record, "completed", "completed")
                LOGGER.info("job completed request_id=%s", record.request_id)
            except BaseException as error:
                with self._lock:
                    record.error = str(error) or error.__class__.__name__
                    record.traceback = traceback_module.format_exc()
                    record.finished_at = _now()
                self._transition(record, "failed", "failed")
                LOGGER.exception("job failed request_id=%s", record.request_id)
            finally:
                self._queue.task_done()


_SINGLETON: JobManager | None = None
_SINGLETON_LOCK = threading.Lock()


def get_job_manager(controller: Any, output_root: Path) -> JobManager:
    """Return the process-wide one-worker manager."""

    global _SINGLETON
    with _SINGLETON_LOCK:
        if _SINGLETON is None:
            _SINGLETON = JobManager(controller, output_root, Path("/content/gradio_outputs"))
        elif _SINGLETON.output_root != Path(output_root).expanduser().resolve():
            raise RuntimeError("the singleton job manager is already configured for another output root")
        return _SINGLETON
