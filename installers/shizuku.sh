#!/usr/bin/env bash
set -uo pipefail

RISH_INSTALLER_URL="${RISH_INSTALLER_URL:-https://tinyurl.com/rish3266}"

echo "=== Shizuku Setup ==="

if command -v rish >/dev/null 2>&1; then
    echo "[+] rish is already installed and available on PATH."
    exit 0
fi

if ! command -v curl >/dev/null 2>&1; then
    echo "[!] curl is required to install rish. Run 'pkg install curl' first." >&2
    exit 1
fi

TMP_INSTALLER="$(mktemp "${TMPDIR:-/tmp}/rish-installer.XXXXXX")" || exit 1
trap 'rm -f "$TMP_INSTALLER"' EXIT

echo "[*] Downloading rish installer..."
if ! curl -fsSL "$RISH_INSTALLER_URL" -o "$TMP_INSTALLER" || [ ! -s "$TMP_INSTALLER" ]; then
    echo "[!] Could not download the rish installer from $RISH_INSTALLER_URL" >&2
    echo "    ToolDroid still works without Shizuku, but advanced metrics are hidden." >&2
    exit 1
fi

echo "[*] Running rish installer..."
if ! bash "$TMP_INSTALLER"; then
    echo "[!] rish installer reported an error." >&2
    exit 1
fi

if command -v rish >/dev/null 2>&1; then
    echo "[+] rish installed successfully."
else
    echo "[!] rish installer finished but 'rish' is not on PATH." >&2
    echo "    Open a new Termux session, or install rish manually." >&2
    exit 1
fi