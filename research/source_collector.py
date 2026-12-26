"""Source collection helpers.

Phase 1: Manual entry focused. Future: optional web collection with human review.
"""
from pathlib import Path
from .source_manager import SourceManager

def collect_manual(project_path: Path, title: str, url: str, notes: str = ""):
    mgr = SourceManager(project_path)
    mgr.add_source(title, url, notes=notes)
    print(f"Source added. Remember to verify facts manually.")
