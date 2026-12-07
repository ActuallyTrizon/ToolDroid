# ToolDroid 🛠️

**ToolDroid** is a specialized system utility suite for Android devices (ADB). It leverages Termux and Shizuku to provide hardware insights (Default) and hidden insights (Shizuku) that standard apps cannot reach.

## 🚀 Advanced Features
* **Simple Monitoring:** standard API and Shizuku `dumpsys` data.
* **Health Metrics:** Calculates actual battery health with Shizuku.
* **Thermal:** Monitor charging current and temperature.

> It hides Shizuku features if you don't have it enabled and connected.

## 🖼️ Gallery
![Result](gallery/example-1.jpg)

## 🚀 Installation & Usage
1. Install [Termux](https://github.com/termux/termux-app) and [Termux:API](https://github.com/termux/termux-api) from F-Droid or GitHub.
2. Download and extract the source code.
3. From the project folder, run the installer:
   ```bash
   bash setup.sh
   ```
   It installs `python`, `termux-api` and `curl`, sets up Shizuku, and registers the `tooldroid` command.
4. Start it:
   ```bash
   tooldroid
   ```

Use `bash setup.sh --skip-shizuku` if you only want the default metrics.

## Shizuku 🦊
Shizuku is optional. It unlocks the advanced battery, thermal, network and process metrics.

1. Install the [Shizuku](https://shizuku.rikka.app/) app and start its service.
2. Run `bash setup.sh` (or `bash installers/shizuku.sh`) to install the `rish` bridge.
3. Run `rish` once to grant Shizuku permission.
4. Launch `tooldroid` — Shizuku metrics appear once `rish` is on `PATH` and authorized.

# You must have Shizuku running for the advanced metrics