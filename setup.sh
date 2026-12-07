#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
SKIP_SHIZUKU=0

for arg in "$@"; do
    case "$arg" in
        --skip-shizuku) SKIP_SHIZUKU=1 ;;
        -h|--help)
            echo "Usage: bash setup.sh [--skip-shizuku]"
            exit 0
            ;;
        *)
            echo "Unknown option: $arg" >&2
            echo "Usage: bash setup.sh [--skip-shizuku]" >&2
            exit 1
            ;;
    esac
done

echo "=== ToolDroid Setup ==="

if [ -z "${PREFIX:-}" ]; then
    echo "[!] \$PREFIX is not set. ToolDroid must be installed inside Termux." >&2
    exit 1
fi

echo "[*] Repository: $REPO_DIR"

echo "[*] Installing dependencies..."
bash "$REPO_DIR/installers/dependencies.sh"

if [ "$SKIP_SHIZUKU" -eq 0 ]; then
    echo "[*] Setting up Shizuku (rish)..."
    if ! bash "$REPO_DIR/installers/shizuku.sh"; then
        echo "[!] Shizuku setup skipped - advanced metrics will stay hidden." >&2
    fi
else
    echo "[*] Skipping Shizuku setup (--skip-shizuku)."
fi

find "$REPO_DIR" -name '__pycache__' -type d -prune -exec rm -rf {} + 2>/dev/null || true

echo "[*] Registering 'tooldroid' command in $PREFIX/bin..."
LAUNCHER="$PREFIX/bin/tooldroid"
chmod +x "$REPO_DIR/tooldroid" 2>/dev/null || true

if [ -x "$REPO_DIR/tooldroid" ]; then
    ln -sf "$REPO_DIR/tooldroid" "$LAUNCHER"
else
    printf '%s\n' '#!/usr/bin/env bash' "exec bash \"$REPO_DIR/tooldroid\" \"\$@\"" > "$LAUNCHER"
    chmod +x "$LAUNCHER"
fi

echo ""
echo "=========================================="
echo "✨ Installation complete! Type 'tooldroid' to run."
echo "=========================================="