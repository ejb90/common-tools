"""Validate the documentation navigation."""

from pathlib import Path

from scripts.check_docs import missing_navigation_pages


def test_navigation_covers_markdown_pages() -> None:
    assert missing_navigation_pages(Path(__file__).resolve().parents[1]) == []
