#!/usr/bin/env bash
set -uo pipefail

echo "=== ToolDroid Dependency Installer ==="

if ! command -v pkg >/dev/null 2>&1; then
    echo "[!] 'pkg' not found - this does not look like Termux." >&2
    echo "    Install Termux from F-Droid/GitHub and rerun setup." >&2
    exit 1
fi

echo "[*] Updating package repositories..."
if ! pkg update -y; then
    echo "[!] 'pkg update' failed - continuing with cached package lists." >&2
fi

echo "[*] Installing Python, Termux-API and Curl..."
if ! pkg install -y python termux-api curl; then
    echo "[!] Failed to install dependencies." >&2
    exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
    echo "[!] python3 is still unavailable after install." >&2
    exit 1
fi

echo "[+] Core dependencies installed successfully."
