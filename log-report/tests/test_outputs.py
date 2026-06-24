import json
from pathlib import Path


def test_report_exists():
    """Success Criterion 1: Create /app/report.json."""
    assert Path("/app/report.json").exists()


def load_report():
    return json.loads(Path("/app/report.json").read_text())


def test_total_requests():
    """Success Criterion 2: Count the total number of requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success Criterion 3: Count the number of unique client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success Criterion 4: Determine the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"