import json
from pathlib import Path

import pytest


REPORT = Path("/app/report.json")


def _load_report():
    try:
        return json.loads(REPORT.read_text())
    except FileNotFoundError:
        pytest.fail("no /app/report.json found")
    except json.JSONDecodeError as exc:
        pytest.fail(f"/app/report.json is not valid JSON: {exc}")


def test_report_exists():
    """Success criterion 1: write the report file at /app/report.json."""
    assert REPORT.exists(), "no /app/report.json found"


def test_report_is_valid_json_object():
    """Success criterion 2: report.json must contain a single valid JSON object."""
    assert isinstance(_load_report(), dict), "report.json is not a JSON object"


def test_required_keys_exact():
    """Success criterion 3: report.json must contain exactly the required keys."""
    assert set(_load_report()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_correct():
    """Success criterion 4: total_requests must equal the non-empty log line count."""
    assert _load_report()["total_requests"] == 6


def test_unique_ips_correct():
    """Success criterion 5: unique_ips must equal the distinct client IP count."""
    assert _load_report()["unique_ips"] == 3


def test_top_path_correct():
    """Success criterion 6: top_path must equal the most frequent request path."""
    assert _load_report()["top_path"] == "/index.html"
