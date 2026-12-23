# City Limits development

- Keep the released traffic simulation usable in native pygame and the browser. The traffic profiles are illustrative; do not describe them as calibrated real-world measurements.
- Work on a separate branch/worktree for substantial changes. Define behavior and test cases before altering simulation math; preserve the user's existing tests and unrelated edits.
- Install requirements in a virtual environment: `python -m pip install -r requirements-dev.txt`. Run `bash scripts/check.sh` for Python, JavaScript and the browser package. Inspect actual gameplay for UI changes.
- Do not expose credentials or live personal data; use fixtures. The container smoke test runs in CI. Keep verification free of deploy credentials.
- Report meaningful diffs, exact test results and any remaining blockers. A new release, tag, merge or production deployment requires the owner's approval.
