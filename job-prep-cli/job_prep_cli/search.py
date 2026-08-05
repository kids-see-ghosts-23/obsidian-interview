"""Full-text search over the generated notes.

Returns a ranked list of ``(vault_relative_path, [(line_no, excerpt), ...])``
pairs. A note matches when every whitespace-separated query term appears
(case-insensitively) in a line.
"""

from __future__ import annotations

from pathlib import Path

from typing import List, Tuple


def search_notes(notes_dir: Path, query: str) -> List[Tuple[str, List[Tuple[int, str]]]]:
    """Search all ``.md`` notes for ``query`` and rank files by hit count."""
    terms = [t.lower() for t in query.split() if t]
    if not terms:
        return []

    hits: dict[str, List[Tuple[int, str]]] = {}
    for md in sorted(notes_dir.rglob("*.md")):
        try:
            lines = md.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
        rel = md.relative_to(notes_dir).as_posix()
        for lineno, line in enumerate(lines, 1):
            low = line.lower()
            if all(term in low for term in terms):
                excerpt = line.strip()
                if len(excerpt) > 220:
                    excerpt = excerpt[:217] + "..."
                hits.setdefault(rel, []).append((lineno, excerpt))

    return sorted(hits.items(), key=lambda item: len(item[1]), reverse=True)
