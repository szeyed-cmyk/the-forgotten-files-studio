"""Storyboard JSON validation and management.

Phase 1: Validate storyboard structure against schema.
"""
from pathlib import Path
from typing import Dict, Any, List
import json
import logging
from pydantic import BaseModel, Field, ValidationError

logger = logging.getLogger(__name__)

class Scene(BaseModel):
    id: int
    chapter: str = ""
    narration: str
    visual_description: str
    image_prompt: str
    duration: float = 6.0
    notes: str = ""

class Storyboard(BaseModel):
    title: str
    project: str
    target_duration_minutes: float
    scenes: List[Scene]

def validate_storyboard(path: Path) -> bool:
    """Validate a storyboard.json file. Returns True if valid."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        storyboard = Storyboard(**data)
        total = sum(s.duration for s in storyboard.scenes)
        logger.info(f"Storyboard valid. {len(storyboard.scenes)} scenes, ~{total/60:.1f} min")
        return True
    except ValidationError as e:
        logger.error(f"Storyboard validation failed:\n{e}")
        return False
    except Exception as e:
        logger.error(f"Error reading storyboard: {e}")
        return False

def load_storyboard(path: Path) -> Storyboard:
    data = json.loads(path.read_text(encoding="utf-8"))
    return Storyboard(**data)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 2 and sys.argv[1] == "validate":
        ok = validate_storyboard(Path(sys.argv[2]))
        sys.exit(0 if ok else 1)
    print("Usage: python -m scripts.storyboard validate <path/to/storyboard.json>")
