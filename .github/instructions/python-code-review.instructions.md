# Python code review instructions

Purpose
-------
Provide a short, actionable checklist reviewers and automated tools can use when reviewing Python changes in this repository.

High-level principles
---------------------
- Correctness: code must do what it claims to do and handle errors gracefully.
- Readability: prefer clear intent over cleverness.
- Minimalism: make the smallest change that solves the problem.
- Security: avoid leaking secrets, protect user data, and validate external inputs.

Checklist for reviewers
-----------------------
1. Functionality
   - Does the change implement the requested behavior? Are edge cases handled?
   - Are error conditions and exceptions handled predictably?

2. Tests
   - Are there unit tests for new logic? Do tests pass locally (`pytest`)?
   - Integration tests that require external services should be clearly marked and skipped by default.

3. Dependencies
   - Are new dependencies justified and minimal?
   - Pin versions in `requirements.txt` and document why the package is required.

4. Security
   - No secrets or credentials in code or committed `.env` files.
   - Validate or sanitize inputs from untrusted sources.

5. Performance & resource usage
   - Are there unnecessary large memory or CPU operations?
   - For model downloads or heavy IO, ensure they're not performed at import time.

6. Style & maintainability
   - Follow PEP8 / project style. Keep functions small and focused.
   - Add docstrings for public functions and modules when behavior isn't obvious.

7. Documentation
   - Update README or usage examples if the change affects how to run the project.

8. CI and reproducibility
   - Ensure the change doesn't break CI; tests should run in a clean venv with pinned deps.

Automated checks to run locally
------------------------------
```powershell
# create & activate venv (one-time per session)
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install pytest flake8

# run tests
pytest -q

# run style checks
flake8 .
```

When in doubt
------------
- Ask for a brief explanation in the PR description of why the change is needed.
- Prefer incremental changes and follow-up PRs for large refactors.
