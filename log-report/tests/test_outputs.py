from pathlib import Path
import json


def load_report():
    report_path = Path("/app/report.json")
    if not report_path.exists():
        raise FileNotFoundError("report.json not found")
    with report_path.open() as f:
        return json.load(f)


def test_total_requests():
    """Verifies Success Criterion 1: total_requests must contain the total number of requests in the log file (6)."""
    data = load_report()
    assert "total_requests" in data, "missing 'total_requests' key"
    assert data["total_requests"] == 6, f"expected 6 total_requests, got {data['total_requests']}"


def test_unique_ips():
    """Verifies Success Criterion 2: unique_ips must contain the number of unique client IP addresses (3)."""
    data = load_report()
    assert "unique_ips" in data, "missing 'unique_ips' key"
    assert data["unique_ips"] == 3, f"expected 3 unique_ips, got {data['unique_ips']}"


def test_top_path():
    """Verifies Success Criterion 3: top_path must contain the path of the most requested page ('/index.html')."""
    data = load_report()
    assert "top_path" in data, "missing 'top_path' key"
    assert data["top_path"] == "/index.html", f"expected top_path to be '/index.html', got '{data['top_path']}'"
