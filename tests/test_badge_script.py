"""The README shows the Dispatcharr registry download badge, and no telemetry badge.

Dustarr sends nothing to a remote server, so the README must not point a badge at one.
The retired gist id is kept here as a literal, so an old badge cannot come back unnoticed.
"""
import pathlib

REPO = pathlib.Path(__file__).resolve().parent.parent
RETIRED_GIST_ID = "b7116c2e44b8250a4995dfe1836da70b"
REGISTRY_BADGE = "https%3A%2F%2Fdispatcharr.github.io%2FPlugins%2Fmetadata%2Fdustarr%2Fmanifest.json"


def test_the_readme_shows_the_registry_badge_and_no_telemetry_badge():
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    assert REGISTRY_BADGE in readme, "README.md does not carry the Hub Downloads registry badge"
    assert "plugin-stats" not in readme, "README.md still points a badge at the telemetry Worker"
    assert RETIRED_GIST_ID not in readme, "README.md still points at the retired gist"
