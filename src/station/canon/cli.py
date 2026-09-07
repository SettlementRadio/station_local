"""Console output for the read-only source check; deliberately independent of runtime settings."""

from pathlib import Path

import typer

from station.canon.check import check_sources


def canon_lint(
    as_json: bool = typer.Option(
        False, "--json", help="emit parsed sources and diagnostics as JSON"
    ),
) -> None:
    """Check canon source structure and explicit links; no model, database or writes."""
    report = check_sources(Path.cwd())
    if as_json:
        typer.echo(report.model_dump_json(indent=2))
    else:
        typer.echo(
            f"{len(report.documents)} content files, {len(report.active_facts)} active facts, "
            f"{len(report.core)} core inputs; {len(report.excluded)} guides/other files excluded"
        )
        for issue in report.issues:
            typer.echo(f"{issue.path}:{issue.line}: {issue.code}: {issue.detail}")
        typer.echo(
            "Source checks only; no contradiction, summary, IP, timeline or retrieval verdict."
        )
    if report.issues:
        raise typer.Exit(code=1)
