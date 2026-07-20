import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Independently recomputed ground truth from environment/access.log,
# not derived from solution/solve.py.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no /app/report.json found"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_exists():
    """Criterion: 'Save your findings' -> /app/report.json must exist."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_total_requests():
    """Criterion: 'how many requests there were' -> total_requests must be correct."""
    data = _load_report()
    assert "total_requests" in data, "missing 'total_requests' key"
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, got {data.get('total_requests')}"
    )


def test_unique_ips():
    """Criterion: 'the clients involved' -> unique_ips must be correct."""
    data = _load_report()
    assert "unique_ips" in data, "missing 'unique_ips' key"
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {data.get('unique_ips')}"
    )


def test_top_path():
    """Criterion: 'which pages were popular' -> top_path must be the single most-requested path."""
    data = _load_report()
    assert "top_path" in data, "missing 'top_path' key"
    assert data["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {data.get('top_path')!r}"
    )