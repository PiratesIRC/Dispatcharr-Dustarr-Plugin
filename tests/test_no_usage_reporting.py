"""Dustarr sends nothing to a remote server. This is the contract for that.

The package folder may hold no reporter, no endpoint name and no opt-in setting. The scan reads
every .py and .json file in the package, so a file added later is covered without a test edit.
"""
import pathlib

from conftest import load_plugin

PACKAGE = pathlib.Path(__file__).resolve().parent.parent / "dustarr"
FORBIDDEN = ("plugin-stats", "usage_client", "UsageReporter", "share_usage_counts")


def _package_files():
    return sorted(p for p in PACKAGE.rglob("*") if p.suffix in (".py", ".json") and "__pycache__" not in p.parts)


def test_the_scan_reads_the_whole_package():
    assert len(_package_files()) > 3


def test_no_package_file_names_the_reporter_or_its_endpoint():
    hits = []
    for path in _package_files():
        text = path.read_text(encoding="utf-8")
        for word in FORBIDDEN:
            if word in text:
                hits.append(f"{path.relative_to(PACKAGE)}: {word}")
    assert hits == []


def test_the_served_settings_have_no_usage_opt_in():
    mod = load_plugin()
    fields = mod.Plugin.__new__(mod.Plugin).fields
    ids = [f.get("id") for f in fields]
    assert "share_usage_counts" not in ids
    assert "_section_usage" not in ids
