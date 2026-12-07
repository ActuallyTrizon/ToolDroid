import time
from cores.shizuku import ShizukuBridge

REFRESH_SECONDS = 3


class CpuCog:
    def __init__(self, engine):
        self.engine = engine
        self.last_check = 0.0
        self.cached_data = None

    def render(self):
        c = self.engine.colors
        now = time.time()

        if self.cached_data is None or now - self.last_check >= REFRESH_SECONDS:
            thermal_raw = ShizukuBridge.execute(
                "cat /sys/class/thermal/thermal_zone*/temp 2>/dev/null | head -n 3"
            )
            cpu_info = ShizukuBridge.execute("dumpsys cpuinfo | head -n 3")

            lines = [f"{c['core']}[ CPU & THERMAL MONITOR ]{c['end']}"]

            temps = []
            for value in (thermal_raw or "").split("\n"):
                value = value.strip()
                if not value.isdigit():
                    continue
                celsius = int(value)
                if celsius >= 1000:
                    celsius = round(celsius / 1000)
                temps.append(f"{celsius}°C")

            if temps:
                lines.append(f"Thermal Zones: {' | '.join(temps)}")
            elif thermal_raw:
                lines.append("Thermal Zones: Reading...")
            else:
                lines.append("Thermal Zones: Unavailable")

            if cpu_info:
                lines.append(f"CPU Load: {cpu_info.splitlines()[0][:32]}")
            else:
                lines.append("CPU Load: Unavailable")

            self.cached_data = lines
            self.last_check = now

        return self.cached_data