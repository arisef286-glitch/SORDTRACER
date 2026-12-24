<div align="center">

# SORDTRACER

**Offline phone-number metadata inspector — desktop GUI + command line, powered by libphonenumber.**

[![CI](https://github.com/arisef286-glitch/SORDTRACER/actions/workflows/ci.yml/badge.svg)](https://github.com/arisef286-glitch/SORDTRACER/actions/workflows/ci.yml)
[![Release](https://github.com/arisef286-glitch/SORDTRACER/actions/workflows/release.yml/badge.svg)](https://github.com/arisef286-glitch/SORDTRACER/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-19e68c.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-1f6feb.svg)](https://www.python.org/)
[![Platform: Windows](https://img.shields.io/badge/platform-Windows-0078d4.svg)](#-download--run)

<img src="docs/screenshot.png" alt="SORDTRACER desktop app showing metadata for +919876543210" width="540">

</div>

---

## Why SORDTRACER?

SORDTRACER takes an international phone number and instantly shows what the numbering
plan says about it: whether it is valid, which region and carrier it belongs to, its
country code, and its timezone(s). Everything runs **100% offline** — no API keys, no
accounts, no network requests, and no data ever leaves your machine.

## ⬇️ Download & Run

**Windows 10/11 (64-bit) — portable, no installation, no Python required.**

- **[Download SORDTRACER.exe](https://github.com/arisef286-glitch/SORDTRACER/releases/latest/download/SORDTRACER.exe)** — from the latest release
- **[Latest release](https://github.com/arisef286-glitch/SORDTRACER/releases/latest)** — includes `SORDTRACER.exe` and `SORDTRACER.exe.sha256`
- **[`dist/SORDTRACER.exe`](dist/SORDTRACER.exe)** — copy checked into this repository

Double-click `SORDTRACER.exe`, enter a number in international format (for example
`+919876543210`), and press **Enter** or click **SCAN**.

> [!NOTE]
> The executable is unsigned, so Windows SmartScreen may show a "Windows protected your PC"
> prompt the first time. Click **More info → Run anyway**. You can verify the release download
> with the SHA-256 checksum published on the [Releases](https://github.com/arisef286-glitch/SORDTRACER/releases) page.
> The release EXE is built by GitHub Actions and the `dist/` copy is built locally from the
> same source, so their hashes can differ slightly.

## ✨ Features

- **Instant metadata** — validity, possibility, region, carrier, country code, national number, timezones
- **100% offline & private** — all lookups use the bundled `phonenumbers` library (Google libphonenumber data)
- **Two interfaces** — a styled Tkinter desktop app and a scriptable CLI (`main.py`)
- **Tiny dependency footprint** — one runtime dependency, `phonenumbers`
- **Reproducible builds** — a checked-in PyInstaller spec, CI builds on every push, and automated releases
- **Tested** — unit tests cover lookup logic and CLI behavior, and run in CI on Windows

## 🚀 Usage

### Desktop app

```powershell
python frontend.py
```

Type a number including the country code (`+91...`, `+1...`, `+44...`) and press **SCAN**.
`Valid` turns emerald when the number passes libphonenumber validation; unparseable input
shows a clear error banner instead of a traceback.

### Command line

```powershell
python main.py
```

```text
Enter phone number with country code: +919876543210
Valid: True
Possible: True
Region: India
Carrier: Airtel
Country Code: +91
National Number: 9876543210
Timezones: Asia/Calcutta
```

### Metadata fields

| Field | Meaning |
| --- | --- |
| **Valid** | Number is valid for its country's numbering plan |
| **Possible** | Number has the right length for its country (may still be unassigned) |
| **Region** | Geographic area associated with the prefix, e.g. `London`, `San Francisco, CA` |
| **Carrier** | Carrier the prefix was originally allocated to (when available) |
| **Country Code** | International calling code, e.g. `+91` |
| **National Number** | Number without the country code |
| **Timezones** | Timezone(s) used by the region, e.g. `Asia/Calcutta` |

## 🛠️ Build from Source

Requirements: Python 3.10+ on Windows (only needed to run from source or build the EXE).

```powershell
git clone https://github.com/arisef286-glitch/SORDTRACER.git
cd SORDTRACER

python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

Run from source:

```powershell
python frontend.py        # desktop app
python main.py            # CLI
```

Build the standalone executable:

```powershell
python -m PyInstaller --clean --noconfirm SORDTRACER.spec
```

The result is written to `dist\SORDTRACER.exe`.

## ✅ Tests

```powershell
python -m unittest discover -s tests -v
```

## 📁 Project Structure

```text
SORDTRACER/
├── .github/
│   ├── ISSUE_TEMPLATE/          # Bug report & feature request forms
│   ├── workflows/
│   │   ├── ci.yml               # Test + build on every push and PR
│   │   └── release.yml          # Build and publish EXE on version tags
│   ├── dependabot.yml           # Weekly dependency & Actions updates
│   └── PULL_REQUEST_TEMPLATE.md
├── dist/
│   └── SORDTRACER.exe           # Prebuilt portable Windows executable
├── docs/
│   └── screenshot.png           # README screenshot
├── tests/
│   └── test_main.py             # Unit tests for lookup + CLI
├── .gitattributes
├── .gitignore
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── frontend.py                  # Tkinter desktop interface
├── LICENSE                      # MIT
├── main.py                      # Lookup engine + CLI
├── README.md
├── requirements-dev.txt
├── requirements.txt
├── SECURITY.md
└── SORDTRACER.spec              # PyInstaller build recipe
```

## 📦 Releases

Releases are automated. To publish a new version:

```powershell
git tag v1.0.0
git push origin v1.0.0
```

The [Release workflow](https://github.com/arisef286-glitch/SORDTRACER/blob/main/.github/workflows/release.yml) runs the tests, rebuilds
`SORDTRACER.exe` from source, generates `SORDTRACER.exe.sha256`, and attaches both to a
new GitHub Release. See [CHANGELOG.md](CHANGELOG.md) for version history.

## ⚠️ Accuracy & Limitations

- A country code is required; national-only formats are rejected.
- Region and carrier come from libphonenumber's **prefix allocation data**, not from live
  network lookups. Mobile number portability means the current carrier can differ, and
  some regions/carriers are reported as `N/A`.
- SORDTRACER does **not** track a device, locate a person, or access any personal data.
  It only interprets public numbering-plan metadata offline.
- The EXE is built for 64-bit Windows; other platforms can run the Python source.

## 🤝 Contributing

Contributions are welcome! Read [CONTRIBUTING.md](CONTRIBUTING.md) and open an issue or a
pull request. For security reports, see [SECURITY.md](SECURITY.md).

## 📄 License

Released under the [MIT License](LICENSE).
