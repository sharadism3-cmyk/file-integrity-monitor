import hashlib
import json
import os
import time

WATCH_DIR = "monitored_files"
BASELINE_FILE = "baseline.json"
CHECK_INTERVAL = 3


def calculate_sha256(filepath):
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()


def scan_directory(directory):
    file_hashes = {}
    for root, _, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)
            file_hashes[filepath] = calculate_sha256(filepath)
    return file_hashes


def create_baseline():
    if not os.path.exists(WATCH_DIR):
        os.makedirs(WATCH_DIR)

    hashes = scan_directory(WATCH_DIR)
    with open(BASELINE_FILE, "w") as f:
        json.dump(hashes, f, indent=4)

    print(f"[+] Baseline created! Tracking {len(hashes)} file(s) in '{WATCH_DIR}'.")


def monitor_files():
    if not os.path.exists(BASELINE_FILE):
        print("[!] No baseline found. Run option 1 first to create one.")
        return

    with open(BASELINE_FILE, "r") as f:
        baseline = json.load(f)

    print(f"[*] Monitoring '{WATCH_DIR}' every {CHECK_INTERVAL}s... (Press Ctrl+C to stop)")

    try:
        while True:
            current = scan_directory(WATCH_DIR)

            for filepath, old_hash in baseline.items():
                if filepath not in current:
                    print(f"[ALERT] DELETED: {filepath}")
                elif current[filepath] != old_hash:
                    print(f"[ALERT] MODIFIED: {filepath}")

            for filepath in current:
                if filepath not in baseline:
                    print(f"[ALERT] NEW FILE ADDED: {filepath}")

            time.sleep(CHECK_INTERVAL)
    except KeyboardInterrupt:
        print("\n[*] Monitoring stopped.")


def main():
    print("=== Cryptographic File Integrity Monitor ===")
    print("1. Collect new Baseline")
    print("2. Begin monitoring files with saved Baseline")
    choice = input("Enter choice (1 or 2): ").strip()

    if choice == "1":
        create_baseline()
    elif choice == "2":
        monitor_files()
    else:
        print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()