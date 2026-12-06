import os
import time
import socket
import threading
from collections import deque
from typing import Any

import psutil
import requests
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

APP_DIR = os.path.dirname(os.path.abspath(__file__))
MACMON_URL = os.getenv("MACPULSE_MACMON_URL", "http://127.0.0.1:9090/json")
SAMPLE_SECONDS = float(os.getenv("MACPULSE_INTERVAL", "1.5"))

app = FastAPI(title="MacPulse")
app.mount("/static", StaticFiles(directory=os.path.join(APP_DIR, "static")), name="static")

psutil.cpu_percent(interval=None)
_prev_net = psutil.net_io_counters()
_prev_time = time.monotonic()
history = deque(maxlen=90)


def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 80))
        return s.getsockname()[0]
    except OSError:
        return "Unavailable"
    finally:
        s.close()


def find_temperature_values(obj: Any, prefix=""):
    found = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = f"{prefix}.{k}" if prefix else str(k)
            if isinstance(v, (int, float)) and "temp" in str(k).lower():
                found[key] = round(float(v), 1)
            else:
                found.update(find_temperature_values(v, key))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            found.update(find_temperature_values(v, f"{prefix}[{i}]"))
    return found


def macmon_metrics():
    try:
        r = requests.get(MACMON_URL, timeout=0.6)
        r.raise_for_status()
        data = r.json()
        return {
            "available": True,
            "temperatures": find_temperature_values(data),
            "raw": data
        }
    except Exception:
        return {"available": False, "temperatures": {}, "raw": None}


def snapshot():
    global _prev_net, _prev_time
    now = time.monotonic()
    net = psutil.net_io_counters()
    elapsed = max(now - _prev_time, 0.001)
    down = (net.bytes_recv - _prev_net.bytes_recv) / elapsed
    up = (net.bytes_sent - _prev_net.bytes_sent) / elapsed
    _prev_net, _prev_time = net, now

    vm = psutil.virtual_memory()
    swap = psutil.swap_memory()
    disk = psutil.disk_usage("/")
    battery = psutil.sensors_battery() if hasattr(psutil, "sensors_battery") else None
    mac = macmon_metrics()

    temps = mac.get("temperatures", {})
    cpu_temp = next((v for k, v in temps.items() if "cpu" in k.lower()), None)
    gpu_temp = next((v for k, v in temps.items() if "gpu" in k.lower()), None)
    if cpu_temp is None and temps:
        cpu_temp = next(iter(temps.values()))

    data = {
        "timestamp": time.time(),
        "hostname": socket.gethostname(),
        "cpu_percent": psutil.cpu_percent(interval=None),
        "cpu_count": psutil.cpu_count(logical=True),
        "load_1m": os.getloadavg()[0] if hasattr(os, "getloadavg") else None,
        "ram_used": vm.used,
        "ram_total": vm.total,
        "ram_percent": vm.percent,
        "swap_used": swap.used,
        "swap_total": swap.total,
        "disk_used": disk.used,
        "disk_total": disk.total,
        "disk_percent": disk.percent,
        "net_down_bps": max(0, down),
        "net_up_bps": max(0, up),
        "battery_percent": battery.percent if battery else None,
        "battery_plugged": battery.power_plugged if battery else None,
        "cpu_temp": cpu_temp,
        "gpu_temp": gpu_temp,
        "temperature_sensors": temps,
        "macmon_available": mac["available"],
    }
    history.append({
        "t": int(data["timestamp"]),
        "cpu": data["cpu_percent"],
        "ram": data["ram_percent"],
        "disk": data["disk_percent"]
    })
    data["history"] = list(history)
    return data


@app.get("/", response_class=HTMLResponse)
def index():
    with open(os.path.join(APP_DIR, "static", "index.html"), encoding="utf-8") as f:
        return f.read()


@app.get("/api/info")
def info():
    return {"hostname": socket.gethostname(), "ip": local_ip(), "macmon_url": MACMON_URL}


@app.get("/api/metrics")
def metrics():
    return snapshot()


@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            data = snapshot()
            await ws.send_json(data)
            import asyncio
            await asyncio.sleep(SAMPLE_SECONDS)
    except WebSocketDisconnect:
        pass
