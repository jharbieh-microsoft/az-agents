# Copilot / Assistant Instructions (repository-level)

Purpose
-------
This file defines recommended behaviors, guardrails, and prompt templates for Copilot-style assistants and contributors working on this repository. Keep it short and editable — it's a guide, not an enforcement mechanism.

How to use
----------
- Developers: add or edit guidance here to influence assistant suggestions and team conventions.
- Assistants: prefer repository-specific guidance in this file over global defaults when making suggestions.

Repository context
------------------
- Language: Python 3.11+ (assumed)
- Purpose: local AI Foundry / OpenAI integration examples and small utilities.
- Expected consumers: developers testing local models, sample scripts that call local services and Azure OpenAI.

Tone and style
--------------
- Be concise and actionable.
- Use concrete code edits and runnable examples where possible.
- Prefer explicit, minimal changes rather than large refactors.

Behavior rules for assistants
-----------------------------
1. Read context first: prefer repository files (README, requirements.txt, scripts) before making assumptions.
2. Ask only essential clarifying questions. If a change can be safely inferred, make the edit and note assumptions.
3. Keep changes minimal and reversible. Small focused PRs are preferred.
4. Do not expose secrets. If a value looks like a secret (API keys, tokens), use placeholders and add instructions for secure storage.
5. When adding dependencies, prefer pinned versions and document why a package was added.

Testing & verification
----------------------
- If you modify runnable code, run lint/tests (if present) and report results.
- When adding dependencies, run a local install in a venv to ensure compatibility.

Prompt templates
----------------
Use these templates when asking the assistant to make repository changes.

1) Small code fix

Context: short description of the problem and the file(s) to edit.

Template:

Please make a minimal fix in `path/to/file.py` to address: <one-line problem>. Keep changes limited to the smallest required edit and add a short test or manual verification steps when relevant.

2) Add dependency

Context: explain why the package is needed and where it's used.

Template:

Add `<package-name>` to `requirements.txt` with a pinned version compatible with Python 3.11 and explain why it's needed. If the package is pre-release or installed from a vendor, note installation instructions.

3) Create setup / run instructions

Context: explain target platform (Windows PowerShell) and required steps.

Template:

Create or update `README.md` with the minimal setup steps to run this repo on Windows PowerShell, including creating a venv, installing `requirements.txt`, and any env variables needed.

Repository-specific rules
-------------------------
- Keep `.env` files with placeholders only; never commit real secrets.
- Ignore virtual environments (`.venv/`, `venv/`) and editor configs (`.vscode/`, `.idea/`).
- When adding sample code for Azure, include guidance for `az login` and credential options (AzureCliCredential vs API key).

Editable checklist for reviewers
------------------------------
- [ ] Does the change include secrets? If yes, replace with placeholders.
- [ ] Are new dependencies pinned and documented?
- [ ] Are instructions for running locally included and accurate for Windows PowerShell?

Contact
-------
If something in this file is unclear or should be changed, update the file and create a short PR describing the improvement.
