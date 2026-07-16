import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _compute_expected():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def _load_report():
    return json.loads(REPORT_PATH.read_text())


def test_criterion_1_report_exists_and_is_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    _load_report()


def test_criterion_2_total_requests_correct():
    """Criterion 2: total_requests equals the actual request count."""
    assert _load_report().get("total_requests") == _compute_expected()["total_requests"]


def test_criterion_3_unique_ips_correct():
    """Criterion 3: unique_ips equals the actual distinct-IP count."""
    assert _load_report().get("unique_ips") == _compute_expected()["unique_ips"]


def test_criterion_4_top_path_correct():
    """Criterion 4: top_path equals the actual most-requested path."""
    assert _load_report().get("top_path") == _compute_expected()["top_path"]