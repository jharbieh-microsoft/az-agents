# Python tests (repository instructions)

Purpose
-------
Quick guidance for running and adding Python tests in this repository. Keep tests fast and focused. Prefer pytest for new tests.

Setup
-----
1. Create and activate a virtual environment (PowerShell):

```powershell
Set-Location -Path 'C:\Source\compass'
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
. .\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pytest
```

2. Run tests with pytest:

```powershell
pytest -q
```

Writing tests
-------------
- Put tests under a `tests/` directory or next to the module as `test_*.py`.
- Keep tests small and deterministic; avoid network calls or heavy model downloads in unit tests.
- Use fixtures for common setup and `tmp_path` for filesystem isolation.

Example test (tests/test_sample.py):

```python
def test_addition():
    assert 1 + 1 == 2
```

Testing guidelines for AI/model code
-----------------------------------
- For code that calls local models or external services, write integration tests that are skipped by default and run only in CI or when an environment variable is present.

Example (skip by default):

```python
import pytest

pytest.skip("Integration tests disabled by default", allow_module_level=True)

def test_model_call():
    # test code that requires local model
    pass
```

CI and reproducibility
----------------------
- Keep runtime requirements pinned in `requirements.txt` for reproducible installs.
- If CI runs tests that need large models, consider using mocked responses or a lightweight local stub.

Quick checklist for PRs that add/modify tests
--------------------------------------------
- [ ] New tests are passing locally with `pytest`.
- [ ] Tests do not require network access unless explicitly marked as integration tests.
- [ ] Test names follow `test_*.py` or `Test*` conventions.
