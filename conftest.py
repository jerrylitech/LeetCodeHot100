import re
from pathlib import Path
from collections import defaultdict

# Track test results per problem directory
_problem_results = defaultdict(lambda: {"passed": 0, "failed": 0, "total": 0})


def pytest_runtest_logreport(report):
    """Record pass/fail status for each test per problem folder."""
    if report.when == "call":
        # Get path of the test file
        test_path = Path(report.fspath if hasattr(report, "fspath") else report.location[0])
        # Find if it belongs to a problems/XXX_... directory
        for parent in [test_path] + list(test_path.parents):
            if parent.parent.name == "problems" and re.match(r"^\d{3}_", parent.name):
                problem_folder = parent.name
                _problem_results[problem_folder]["total"] += 1
                if report.passed:
                    _problem_results[problem_folder]["passed"] += 1
                elif report.failed:
                    _problem_results[problem_folder]["failed"] += 1
                break


def pytest_sessionfinish(session, exitstatus):
    """Auto-mark passed problems as [x] in README.md."""
    if not _problem_results:
        return

    root_dir = Path(session.config.rootdir)
    readme_path = root_dir / "README.md"
    if not readme_path.exists():
        return

    readme_content = readme_path.read_text(encoding="utf-8")
    updated = False

    for problem_folder, stats in _problem_results.items():
        # Problem is considered solved if at least 1 test ran and 0 failed
        if stats["total"] > 0 and stats["failed"] == 0 and stats["passed"] == stats["total"]:
            num_match = re.match(r"^(\d{3})_", problem_folder)
            if not num_match:
                continue
            num_str = num_match.group(1)
            num_int = int(num_str)

            # Match table row for this problem: e.g. | [01](problems/001_... | ... | [ ] |
            pattern = rf"(\|\s*\[0*{num_int}\]\([^)]+\)\s*\|.*?\|\s*)\[ \](\s*\|)"
            if re.search(pattern, readme_content):
                readme_content = re.sub(pattern, r"\g<1>[x]\g<2>", readme_content)
                updated = True
                print(f"\n🎉 [README] Auto-marked problem #{num_int:02d} as completed!")

    if updated:
        readme_path.write_text(readme_content, encoding="utf-8")
