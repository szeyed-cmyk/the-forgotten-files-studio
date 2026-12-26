"""CLI entry point for The Forgotten Files Studio."""
import typer
from pathlib import Path
from rich.console import Console
from rich.table import Table

app = typer.Typer(help="The Forgotten Files Studio — Documentary Production Pipeline")
console = Console()

@app.command()
def validate(storyboard: Path = typer.Argument(..., help="Path to storyboard.json")):
    """Validate a storyboard JSON file."""
    from scripts.storyboard import validate_storyboard
    ok = validate_storyboard(storyboard)
    if ok:
        console.print("[green]✓ Storyboard is valid[/green]")
    else:
        console.print("[red]✗ Storyboard validation failed[/red]")
        raise typer.Exit(1)

@app.command()
def sources(project: Path = typer.Argument("projects/mary_celeste")):
    """List sources for a project."""
    from research.source_manager import SourceManager
    mgr = SourceManager(project)
    srcs = mgr.list_sources()
    table = Table(title=f"Sources — {project.name}")
    table.add_column("Title")
    table.add_column("URL")
    table.add_column("Verified")
    for s in srcs:
        table.add_row(s.get("title", ""), s.get("url", ""), str(s.get("verified", False)))
    console.print(table)
    if not srcs:
        console.print("[yellow]No sources recorded yet.[/yellow]")

@app.command()
def status(project: Path = typer.Argument("projects/mary_celeste")):
    """Show project status."""
    from research.fact_checker import FactChecker
    from voice.narration_manager import NarrationManager
    fc = FactChecker(project)
    nm = NarrationManager(project)
    console.print(f"[bold]Project:[/bold] {project}")
    console.print(f"Research approved: {'Yes' if fc.is_approved() else 'No'}")
    console.print(f"Narration present: {'Yes' if nm.has_narration() else 'No'}")
    console.print(f"Research.md: {'Yes' if (project / 'research.md').exists() else 'No'}")
    console.print(f"Script.md: {'Yes' if (project / 'script.md').exists() else 'No'}")
    console.print(f"Storyboard: {'Yes' if (project / 'storyboard.json').exists() else 'No'}")

if __name__ == "__main__":
    app()
