# MacPulse — MacBook Air M2 → Samsung J2 Pro

A local-network, browser-based system dashboard. The Mac hosts the dashboard; the Samsung opens it in Chrome. No cloud account is required.

## Metrics
- CPU utilization and logical core count
- RAM use, swap use
- Root volume capacity
- Network receive/send rates
- Battery percentage/charging state where macOS exposes it
- Apple Silicon temperature sensor values through `macmon` (optional)
- 90-sample CPU/RAM history

## Requirements
- Apple Silicon Mac running macOS
- Python 3.10+
- Homebrew (recommended)
- Samsung J2 Pro with a browser that supports WebSockets
- Both devices on the same trusted Wi-Fi network

## 1. Install tools on the Mac

```bash
brew install python macmon
```

Check:

```bash
python3 --version
macmon --version
```

`macmon` supports Apple Silicon telemetry and provides JSON over HTTP. Its temperature and power readings rely on macOS private interfaces, so availability can vary with macOS versions. See https://github.com/vladkens/macmon

## 2. Start macmon's local sensor endpoint

In Terminal window 1:

```bash
macmon serve --host 127.0.0.1 --port 9090
```

Check the JSON endpoint locally:

```bash
curl http://127.0.0.1:9090/json
```

Keep this terminal running. If macmon is unavailable, MacPulse still works for CPU, RAM, storage, network and battery; temperature will show unavailable.

## 3. Install MacPulse

In Terminal window 2, enter the folder containing this project:

```bash
cd ~/macpulse
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If you extracted the ZIP somewhere else, change the `cd` path accordingly.

## 4. Start the dashboard

```bash
uvicorn server:app --host 0.0.0.0 --port 8765
```

Find the Mac's Wi-Fi IP address:

```bash
ipconfig getifaddr en0
```

On the Samsung, connect to the same Wi-Fi and open:

```text
http://MAC_IP_ADDRESS:8765
```

Replace `MAC_IP_ADDRESS` with the value returned by the command, e.g. `192.168.1.25`.

If macOS asks whether Python may accept incoming connections, allow it on your trusted private network.

## 5. Make the Samsung a dedicated display

1. Open the dashboard URL in Chrome.
2. Rotate the phone to landscape.
3. Use Chrome's full-screen option if available, or add the page to the home screen.
4. Set screen timeout to a suitable duration.
5. Keep the phone on a stable charger, but avoid heat buildup and swollen/aged batteries.

The dashboard updates over a WebSocket every ~1.5 seconds. It automatically reconnects if the connection drops.

## Security
- This initial version is intended only for a trusted home/work LAN.
- The web server listens on all Mac network interfaces so the phone can reach it.
- Do not port-forward port 8765, expose it to the public internet, or use it on untrusted public Wi-Fi.
- The macmon endpoint is bound to localhost and is not directly exposed to the LAN.
- Stop the dashboard with Ctrl+C; stop macmon with Ctrl+C.

## Troubleshooting
- Phone cannot connect: confirm both devices are on the same Wi-Fi, check `ipconfig getifaddr en0`, and allow incoming Python connections in macOS Firewall.
- `macmon` unavailable: check `brew services` is not needed; run `macmon serve` in its own Terminal window and test `curl http://127.0.0.1:9090/json`.
- Temperature says N/A: update macOS/macmon; some sensor fields may not be exposed on a given system.
- Blank or old browser: try Chrome or Firefox if compatible, and reload the page.
- No battery percentage: the Mac's battery interface may not expose it to psutil on that OS version.

## Notes
- CPU percentage is sampled by psutil.
- Disk capacity shown is the filesystem containing `/`.
- This does not show a separate GPU percentage in this starter build. macmon JSON is available locally for future GPU/power panels.
- This is a monitoring dashboard, not a thermal safety controller.
