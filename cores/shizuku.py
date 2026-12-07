import shutil
import subprocess

RISH_BIN = "rish"
TIMEOUT_SECONDS = 5


class ShizukuBridge:
    @staticmethod
    def is_available() -> bool:
        """True when the Shizuku 'rish' binary can be found on PATH."""
        return shutil.which(RISH_BIN) is not None

    @staticmethod
    def execute(command: str) -> str | None:
        """
        Executes a shell command with Shizuku privileges via 'rish'.
        Returns stdout as a string, or None if rish is missing or the command fails.
        """
        if not ShizukuBridge.is_available():
            return None

        try:
            result = subprocess.run(
                [RISH_BIN, "-c", command],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=TIMEOUT_SECONDS,
            )
        except (OSError, subprocess.SubprocessError):
            return None

        if result.returncode != 0:
            return None
        return result.stdout.strip() or None