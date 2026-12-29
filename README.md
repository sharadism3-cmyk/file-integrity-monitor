# file-integrity-monitor
# Cryptographic File Integrity Monitoring System

A beginner-friendly Python File Integrity Monitoring (FIM) tool that computes **SHA-256** hashes for files in a watched directory, saves a baseline snapshot to `baseline.json`, and continuously checks for modified, deleted, or newly added files.

## Project Structure

- `fim.py` — CLI application for creating a baseline and running live integrity checks.
- `baseline.json` — Saved SHA-256 hash snapshot of tracked files.
- `monitored_files/` — Sample directory being monitored (`config.txt`, `users.txt`).
- `README.md` — Project overview and usage instructions.

## How It Works

1. **Baseline Creation (`1`)**: Walks `monitored_files/`, reads each file in 4 KB chunks (`"rb"`), calculates its SHA-256 hex digest using `hashlib.sha256()`, and writes the `{filepath: hash}` map to `baseline.json`.
2. **Continuous Monitoring (`2`)**: Loads `baseline.json` and re-scans `monitored_files/` every 3 seconds (`CHECK_INTERVAL`), reporting:
   - `[ALERT] DELETED` — file was in `baseline.json` but is missing.
   - `[ALERT] MODIFIED` — file exists in both, but its SHA-256 hash changed.
   - `[ALERT] NEW FILE ADDED` — file is present now but was not in `baseline.json`.

## Usage (GitHub Codespaces)

1. Create a baseline:
   ```bash
   python3 fim.py 