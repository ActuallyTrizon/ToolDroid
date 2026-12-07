import time

from cores.shizuku import ShizukuBridge

REFRESH_SECONDS = 5


class ProcessesCog:
    def __init__(self, engine):
        self.engine = engine
        self.last_check = 0.0
        self.cached_data = []

    def render(self):
        c = self.engine.colors
        now = time.time()

        if not self.cached_data or now - self.last_check >= REFRESH_SECONDS:
            raw_ps = ShizukuBridge.execute("ps -A -o NAME,%CPU --sort=-%CPU 2>/dev/null | head -n 4")
            lines = [f"{c['core']}[ TOP PROCESSES ]{c['end']}"]

            rows = [row.strip() for row in (raw_ps or "").split("\n")[1:] if row.strip()]
            if rows:
                lines.extend(f"  {row[:33]}" for row in rows)
            else:
                lines.append("  Process list restricted or unavailable.")

            self.cached_data = lines
            self.last_check = now

        return self.cached_data