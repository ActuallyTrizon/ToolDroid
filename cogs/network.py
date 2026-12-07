import time

from cores.shizuku import ShizukuBridge

REFRESH_SECONDS = 4


class NetworkCog:
    def __init__(self, engine):
        self.engine = engine
        self.last_check = 0.0
        self.cached_data = []

    def render(self):
        c = self.engine.colors
        now = time.time()

        if not self.cached_data or now - self.last_check >= REFRESH_SECONDS:
            net_raw = ShizukuBridge.execute("ip route show 2>/dev/null | head -n 2")
            lines = [f"{c['core']}[ NETWORK MONITOR ]{c['end']}"]

            routes = [line.strip() for line in (net_raw or "").split("\n") if line.strip()]
            if routes:
                lines.extend(f"  {route[:33]}" for route in routes)
            else:
                lines.append("  Network status: Unavailable")

            self.cached_data = lines
            self.last_check = now

        return self.cached_data