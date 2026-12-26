"""Basic tests for Phase 1 modules."""
import pytest
from pathlib import Path
import sys

# Allow imports from project root
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.storyboard import validate_storyboard, load_storyboard
from research.source_manager import SourceManager

def test_storyboard_valid():
    path = Path("projects/mary_celeste/storyboard.json")
    assert validate_storyboard(path) is True

def test_storyboard_load():
    path = Path("projects/mary_celeste/storyboard.json")
    sb = load_storyboard(path)
    assert sb.title.startswith("The Mary Celeste")
    assert len(sb.scenes) >= 5

def test_source_manager():
    mgr = SourceManager(Path("projects/mary_celeste"))
    sources = mgr.list_sources()
    assert isinstance(sources, list)
    assert len(sources) >= 1
