"""Script writer module.

Phase 1: Placeholder. Human or external LLM generates scripts.
Future: Optional integration with Claude/OpenAI for original scripts.
"""
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class ScriptWriter:
    def __init__(self, project_path: Path):
        self.project_path = Path(project_path)
        self.script_file = self.project_path / "script.md"

    def load_script(self) -> str:
        if not self.script_file.exists():
            raise FileNotFoundError("script.md not found")
        return self.script_file.read_text(encoding="utf-8")

    def save_script(self, content: str) -> None:
        self.script_file.write_text(content, encoding="utf-8")
        logger.info(f"Script saved to {self.script_file}")
