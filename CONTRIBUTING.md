# Contributing to SORDTRACER

Thanks for taking the time to improve SORDTRACER!

## Getting set up

```powershell
git clone https://github.com/arisef286-glitch/SORDTRACER.git
cd SORDTRACER
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

## Ground rules

- Be kind and respectful — see [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Keep the app **fully offline** — no telemetry, no network calls, no external APIs.
- Keep the runtime dependencies to `phonenumbers` only.
- Add or update tests in `tests/` for changes to lookup logic or the CLI.
- Keep the UI and CLI field names in sync (`FIELDS` in `main.py`).

## Before opening a pull request

```powershell
python -m unittest discover -s tests -v
python -m PyInstaller --clean --noconfirm SORDTRACER.spec
```

Both the unit tests and the executable build run in CI on every pull request.

## Commit messages

Short, imperative summaries are preferred, e.g. `Add timezone fallback for unknown regions`.

## Reporting bugs

Use the bug report issue template and include:

- Your Windows version
- Whether you ran the EXE or the Python source
- The number you tested (use a public/example number, never someone's private number)
- What you expected versus what happened
