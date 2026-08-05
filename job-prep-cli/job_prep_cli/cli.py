"""Command-line interface for job-prep-cli.

Commands:
  init       Create the base folder structure and a main README.md index.
  generate   Research and produce .md notes for the given topic(s).
  update     Refresh previously generated notes and update timestamps.
  search     Perform a full-text search across all notes.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

import typer
from rich.console import Console
from rich.progress import BarColumn, Progress, TextColumn, TimeElapsedColumn
from rich.table import Table

from . import __version__, structure
from .generator import init_notes, run_generation
from .search import search_notes

APP_HELP = (
    "Generate a complete, interlinked Markdown knowledge base for 15-20 LPA "
    "software engineering interviews in the current Indian job market."
)

console = Console()


def _version_callback(value: bool) -> None:
    if value:
        console.print(f"job-prep-cli version {__version__}")
        raise typer.Exit()


app = typer.Typer(add_completion=False, no_args_is_help=True, help=APP_HELP)


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        "-V",
        is_eager=True,
        callback=_version_callback,
        help="Show the version and exit.",
    ),
) -> None:
    """job-prep-cli: interview-prep knowledge base generator."""


def _resolve_topics(topic_args: list[str] | None, all_topics: bool) -> list[tuple[str, structure.Topic]]:
    if all_topics and topic_args:
        raise typer.BadParameter("Use either --topic or --all, not both.")
    if all_topics:
        return structure.all_topics()
    if not topic_args:
        raise typer.BadParameter("Provide --topic <topic> or --all.")
    result: list[tuple[str, structure.Topic]] = []
    seen: set[tuple[str, str]] = set()
    for query in topic_args:
        matches = structure.resolve(query)
        if not matches:
            names = ", ".join(t.filename for _, t in structure.all_topics())
            raise typer.BadParameter(f"Unknown topic {query!r}. Try one of: {names}")
        for item in matches:
            key = (item[0], item[1].filename)
            if key not in seen:
                seen.add(key)
                result.append(item)
    return result


@app.command("init")
def init_cmd(
    out: str = typer.Option("job-prep-notes", "--out", "-o", help="Output directory for the knowledge base."),
) -> None:
    """Create the base folder structure and a main README.md index."""
    notes_dir = Path(out)
    init_notes(notes_dir, date.today())
    console.print(f"[bold green]Initialised[/bold green] knowledge base at [bold]{notes_dir}[/bold].")


@app.command("generate")
def generate_cmd(
    topic: list[str] = typer.Option(
        None,
        "--topic",
        "-t",
        help="Topic to generate. Repeatable. Accepts 'arrays', 'dsa' or 'dsa/arrays'.",
    ),
    all_topics: bool = typer.Option(False, "--all", help="Generate every topic."),
    use_llm: bool = typer.Option(
        False,
        "--use-llm",
        help="Generate fresh content via an LLM (requires OPENAI_API_KEY). Falls back to built-in content otherwise.",
    ),
    scrape: bool = typer.Option(
        False,
        "--scrape",
        help="Politely fetch web reference material (robots.txt aware) to seed LLM generation.",
    ),
    out: str = typer.Option("job-prep-notes", "--out", "-o", help="Output directory for the knowledge base."),
) -> None:
    """Research and produce .md notes for the given topic(s)."""
    topics = _resolve_topics(topic, all_topics)
    notes_dir = Path(out)
    notes_dir.mkdir(parents=True, exist_ok=True)
    with Progress(
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TimeElapsedColumn(),
        console=console,
    ) as progress:
        task = progress.add_task("Generating notes", total=len(topics))
        run_generation(notes_dir, topics, use_llm=use_llm, scrape=scrape,
                       progress=progress, task=task, log=console.print)
    console.print(f"[green]Generated[/green] {len(topics)} note(s) in [bold]{notes_dir}[/bold].")
    console.print("Notes are interlinked and the README index is up to date. Run 'job-prep search <query>' to search them.")


@app.command("update")
def update_cmd(
    use_llm: bool = typer.Option(
        False,
        "--use-llm",
        help="Regenerate existing notes with fresh LLM content (requires OPENAI_API_KEY).",
    ),
    scrape: bool = typer.Option(
        False,
        "--scrape",
        help="Re-fetch web reference material before regenerating (pairs with --use-llm).",
    ),
    out: str = typer.Option("job-prep-notes", "--out", "-o", help="Knowledge base directory."),
) -> None:
    """Refresh previously generated notes and update timestamps."""
    notes_dir = Path(out)
    if not notes_dir.exists():
        raise typer.BadParameter(f"Directory {notes_dir} does not exist. Run 'init' or 'generate' first.")
    existing = structure.topics_for_existing_notes(notes_dir)
    if not existing:
        console.print("[yellow]No existing notes found. Run 'generate --all' first.[/yellow]")
        raise typer.Exit(code=0)
    with Progress(
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TimeElapsedColumn(),
        console=console,
    ) as progress:
        task = progress.add_task("Updating notes", total=len(existing))
        run_generation(notes_dir, existing, use_llm=use_llm, scrape=scrape,
                       progress=progress, task=task, log=console.print)
    console.print(f"[green]Updated[/green] {len(existing)} note(s) and refreshed timestamps.")


@app.command("search")
def search_cmd(
    query: str = typer.Argument(..., help="Space-separated terms; notes matching every term are returned."),
    out: str = typer.Option("job-prep-notes", "--out", "-o", help="Knowledge base directory to search."),
) -> None:
    """Full-text search across all notes; prints matching files with excerpts."""
    notes_dir = Path(out)
    if not notes_dir.exists():
        raise typer.BadParameter(f"Directory {notes_dir} does not exist. Run 'generate' first.")
    ranked = search_notes(notes_dir, query)
    if not ranked:
        console.print(f"No notes match [bold]{query}[/bold].")
        raise typer.Exit(code=0)
    table = Table(title=f"Search results for: {query}")
    table.add_column("File", style="cyan")
    table.add_column("Line", justify="right", style="magenta")
    table.add_column("Excerpt", style="white")
    for rel, hits in ranked:
        for lineno, excerpt in hits[:5]:
            table.add_row(rel, str(lineno), excerpt)
        if len(hits) > 5:
            table.add_row(rel, "...", f"[dim]+{len(hits) - 5} more matches[/dim]")
    console.print(table)


if __name__ == "__main__":
    app()
