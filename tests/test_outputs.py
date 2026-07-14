import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    assert REPORT_PATH.exists(), "no /app/report.json found"


def test_report_contents():
    data = json.loads(REPORT_PATH.read_text())
    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"
