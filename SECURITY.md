# Security Policy

## Supported versions

The latest release on the [Releases](https://github.com/arisef286-glitch/SORDTRACER/releases/latest) page receives fixes.

## Design

SORDTRACER is an offline desktop application. It performs no network requests and
stores/transmits no user data. Phone numbers entered in the app are processed in memory
only and are never logged or persisted.

## Reporting a vulnerability

Please **do not** open a public issue for security problems. Instead, use GitHub's
private vulnerability reporting on this repository (Security → Report a vulnerability).
Include a description of the issue and steps to reproduce it. You can expect an initial
response within a few days.

## Verifying the download

Release binaries are built from source by the GitHub Actions workflow in this repository,
and each release includes a `SORDTRACER.exe.sha256` checksum file:

```powershell
Get-FileHash .\SORDTRACER.exe -Algorithm SHA256
```
