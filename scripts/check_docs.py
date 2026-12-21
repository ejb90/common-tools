"""Checks shared by the documentation tests."""

from pathlib import Path


def missing_navigation_pages(root: Path) -> list[str]:
    """Return Markdown pages absent from the navigation configuration."""
    nav = (root / "mkdocs.yml").read_text().split("\nnav:\n", 1)[1].split("\nplugins:", 1)[0]
    return sorted(
        page.relative_to(root / "docs").as_posix()
        for page in (root / "docs").rglob("*.md")
        if page.relative_to(root / "docs").as_posix() not in nav
    )
