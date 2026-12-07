import json
import subprocess
import time

from cores.shizuku import ShizukuBridge

API_CACHE_SECONDS = 1.0
HW_CACHE_SECONDS = 2.0
SUBPROCESS_TIMEOUT = 5


def _parse_capacity(value: str | None) -> int:
    """Parses capacities like '5200', '5,200' or '5200000' into mAh."""
    if not value:
        return 0
    digits = value.replace(",", "").strip()
    if not digits.isdigit():
        return 0
    capacity = int(digits)
    if capacity > 20000:
        capacity //= 1000
    return capacity


class BatteryCog:
    def __init__(self, engine):
        self.engine = engine
        self.design_capacity = 5200  # Change to your phone's design capacity if needed
        self.last_api_check = 0.0
        self.cached_api = None
        self.last_hw_check = 0.0
        self.cached_hw = None

    def fetch_api_data(self):
        now = time.time()
        if now - self.last_api_check < API_CACHE_SECONDS:
            return self.cached_api
        self.last_api_check = now

        try:
            result = subprocess.run(
                ["termux-battery-status"],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                text=True,
                timeout=SUBPROCESS_TIMEOUT,
            )
            raw = result.stdout.strip()
            self.cached_api = json.loads(raw) if result.returncode == 0 and raw else None
        except (OSError, subprocess.SubprocessError, json.JSONDecodeError):
            self.cached_api = None
        return self.cached_api

    def fetch_hw_data(self):
        now = time.time()
        if now - self.last_hw_check < HW_CACHE_SECONDS:
            return self.cached_hw
        self.last_hw_check = now

        raw_dump = ShizukuBridge.execute("dumpsys battery")
        if raw_dump:
            adv = {}
            for line in raw_dump.split("\n"):
                if ":" in line:
                    key, value = line.split(":", 1)
                    adv[key.strip().lower()] = value.strip()
            self.cached_hw = adv
        return self.cached_hw

    def render(self):
        api = self.fetch_api_data()
        hw = self.fetch_hw_data()

        c = self.engine.colors
        if not api:
            return [f"{c['fail']}ERROR: Termux API Unreachable{c['end']}"]

        pct = api.get("percentage", 0)
        temp = api.get("temperature", 0)
        current_ma = api.get("current", 0)

        lines = [
            f"State:  {api.get('status')} ({pct}%)",
            f"{c['core']}[ DEFAULT MONITOR ]{c['end']}",
            f"Temperature:  {temp}°C",
            f"Current:    {current_ma} mA",
        ]

        if hw:
            f_cap = _parse_capacity(hw.get("full charge capacity") or hw.get("charge full"))
            max_val = f_cap if f_cap > 0 else self.design_capacity
            lines.append(f"{c['shizuku']}[ SHIZUKU MONITOR ]{c['end']}")
            if self.design_capacity > 0:
                health_val = (max_val / self.design_capacity) * 100
                lines.append(f"Battery Health:      {health_val:.1f}%")
            lines.append(f"Listed Capacity:     {max_val} mAh")
        else:
            lines.append("\033[2mShizuku: Not Authorized / Offline\033[0m")

        return lines