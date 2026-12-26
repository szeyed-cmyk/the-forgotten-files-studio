"""Narration manager.

Phase 1: Support for imported MP3/WAV files.
Validates presence and basic duration later with ffprobe.
"""
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class NarrationManager:
    def __init__(self, project_path: Path):
        self.project_path = Path(project_path)
        self.narration_file = self.project_path / "narration.mp3"

    def has_narration(self) -> bool:
        return self.narration_file.exists() or (self.project_path / "narration.wav").exists()

    def get_narration_path(self) -> Path | None:
        for ext in [".mp3", ".wav", ".m4a"]:
            p = self.project_path / f"narration{ext}"
            if p.exists():
                return p
        return None
