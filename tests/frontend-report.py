"""Fails unless every test passed and the required composer checks ran. Names each failure."""
import json
import sys

context, *paths = sys.argv[1:]
passed, problems = [], []
for path in paths:
    try:
        with open(path) as file:
            report = json.load(file)
    except (OSError, ValueError):
        problems.append(f"No test report: {path}")
        continue
    for suite in report["testResults"]:
        name = suite["name"].split("/src/")[-1]
        cases = suite["assertionResults"]
        if suite["status"] == "failed" and not any(case["status"] == "failed" for case in cases):
            problems.append(f"{name}: did not run. {suite.get('message', '')[:300]}")
        for case in cases:
            if case["status"] == "passed":
                passed.append(case["fullName"])
            elif case["status"] == "failed":
                reason = (case.get("failureMessages") or [""])[0].splitlines()
                problems.append(f"{name}: {case['fullName']}: {reason[0][:200] if reason else ''}")
required = ["a new draft does not load", "sends a Codex follow-up", "patch gate retries"]
if context == "yes":
    required += ["patch gate observes", "patch gate survives start", "patch gate survives peekFormattedContext",
                 "patch gate records pointer gestures"]
problems += [f"Missing check: {name}" for name in required
             if not any(test.startswith(name) for test in passed)]
print(f"{len(passed)} tests passed, {len(problems)} problems")
if problems:
    sys.exit("\n".join(problems))
