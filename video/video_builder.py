"""Video builder using MoviePy + FFmpeg.

Phase 1: Stub. Full assembly in Phase 5.
"""
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class VideoBuilder:
    def __init__(self, project_path: Path):
        self.project_path = Path(project_path)

    def render(self) -> Path:
        logger.warning("Video rendering not yet implemented (Phase 5).")
        raise NotImplementedError("Video builder is Phase 5. Use manual FFmpeg for now.")
