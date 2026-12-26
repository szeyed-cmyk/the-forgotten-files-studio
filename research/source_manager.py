"""Research source management for The Forgotten Files Studio.

Phase 1: Load, list, and validate research documents.
Human approval is required before scripting.
"""
from pathlib import Path
from typing import List, Dict, Any
import yaml
import logging

logger = logging.getLogger(__name__)

class SourceManager:
    def __init__(self, project_path: Path):
        self.project_path = Path(project_path)
        self.research_file = self.project_path / "research.md"
        self.sources_file = self.project_path / "sources.yaml"

    def list_sources(self) -> List[Dict[str, Any]]:
        """List recorded sources from sources.yaml if it exists."""
        if not self.sources_file.exists():
            logger.info("No sources.yaml found. Create one to track sources.")
            return []
        with open(self.sources_file, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        return data.get("sources", [])

    def add_source(self, title: str, url: str, publication: str = "", notes: str = "") -> None:
        """Add a source to sources.yaml."""
        sources = self.list_sources()
        sources.append({
            "title": title,
            "url": url,
            "publication": publication,
            "notes": notes,
            "verified": False
        })
        data = {"sources": sources}
        with open(self.sources_file, "w", encoding="utf-8") as f:
            yaml.dump(data, f, default_flow_style=False, sort_keys=False)
        logger.info(f"Added source: {title}")

    def research_exists(self) -> bool:
        return self.research_file.exists()

    def load_research(self) -> str:
        if not self.research_exists():
            raise FileNotFoundError(f"research.md not found in {self.project_path}")
        return self.research_file.read_text(encoding="utf-8")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "list":
        proj = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("projects/mary_celeste")
        mgr = SourceManager(proj)
        print(f"Sources for {proj}:")
        for s in mgr.list_sources():
            print(f"  - {s.get('title')} ({s.get('url')})")
