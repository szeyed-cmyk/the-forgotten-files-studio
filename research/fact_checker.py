"""Fact checking utilities.

Phase 1: Basic structure. Human remains responsible for verification.
Never auto-generate historical claims.
"""
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class FactChecker:
    def __init__(self, project_path: Path):
        self.project_path = Path(project_path)

    def mark_research_approved(self) -> None:
        """Mark that a human has approved the research document."""
        flag = self.project_path / ".research_approved"
        flag.write_text("approved by human\n", encoding="utf-8")
        logger.info("Research marked as human-approved.")

    def is_approved(self) -> bool:
        return (self.project_path / ".research_approved").exists()

    def require_approval(self) -> None:
        if not self.is_approved():
            raise PermissionError(
                "Research not approved. Run fact checker to mark approval after human review."
            )
