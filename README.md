# 🚀 MacPulse

### Your Mac. Your Metrics. Your Dashboard.

**A real-time macOS system monitoring dashboard accessible from your smartphone or any browser-enabled device.**

![macOS](https://img.shields.io/badge/macOS-Apple%20Silicon-lightgrey?logo=apple)
![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![Monitoring](https://img.shields.io/badge/Monitoring-Real--Time-00C7B7)
![Status](https://img.shields.io/badge/Status-Active%20Development-success)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📸 Dashboard Preview

![MacPulse Dashboard](screenshots/macpulse-dashboard.png)

*MacPulse running on a MacBook Air M2, accessed through a Samsung Galaxy J2 Pro (2016).*

## 🌟 About the Project

**MacPulse** is a lightweight, real-time system monitoring solution developed to transform an ordinary smartphone into a dedicated monitoring display for a MacBook.

It provides a professional, Grafana-inspired dashboard that displays essential macOS performance metrics through a responsive web interface.

Powered by Python, FastAPI, WebSockets, and system monitoring libraries, MacPulse collects system information from the host Mac and streams it to connected devices over a local network.

The project was developed and tested using a **MacBook Air M2 and Samsung Galaxy J2 Pro (2016)**, demonstrating how an older Android smartphone can be repurposed into a useful monitoring gadget.

No dedicated Android application is required. Simply open the dashboard in a mobile browser.

## ✨ Features

### System Monitoring

| Metric | Description |
|---|---|
| CPU Utilization | Real-time processor utilization |
| Memory Usage | RAM utilization and available memory |
| SSD Storage | Disk space utilization |
| CPU Temperature | Apple Silicon temperature readings |
| GPU Temperature | Thermal sensor readings where supported |
| Network Download | Current network receive rate |
| Network Upload | Current network transmit rate |
| Battery | Battery percentage and charging status |
| Swap Usage | Swap memory consumption |

### Dashboard Capabilities

- Real-time monitoring with WebSockets.
- CPU and memory performance history.
- CPU and GPU thermal sensor readings where supported.
- System hostname, processor cores and system load.
- Responsive desktop and mobile interface.
- Local network access.
- Dark, Grafana-inspired dashboard design.

## 🖥️ Tested Environment

| Component | Configuration |
|---|---|
| Host Device | MacBook Air M2 |
| Processor | Apple Silicon |
| Client Device | Samsung Galaxy J2 Pro (2016) |
| Backend | Python + FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Communication | WebSockets |
| Browser | Google Chrome |
| Connection | Local Wi-Fi / Mobile Hotspot |

## 🏗️ Architecture

```mermaid
flowchart TD
    A[MacBook Air M2] --> B[Python Backend]
    B --> C[FastAPI Server]
    B --> D[psutil]
    B --> E[macmon - Optional]
    C --> F[WebSocket Communication]
    F --> G[Local Network]
    G --> H[Android Smartphone]
    H --> I[Browser Dashboard]
```

### Technology Stack

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| System Monitoring | psutil |
| Temperature Integration | macmon |
| Communication | WebSockets |
| Frontend | HTML, CSS, JavaScript |
| Visualization | JavaScript Charts |

## 📁 Project Structure

```text
MacPulse/
├── server.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── screenshots/
│   └── macpulse-dashboard.png
└── static/
    └── index.html
```

## ⚙️ Installation and Setup

### 1. Requirements

- macOS system.
- Python 3.
- Homebrew (recommended).
- Android smartphone or browser-enabled device.
- Wi-Fi network or mobile hotspot allowing communication between devices.

### 2. Clone the Repository

```bash
git clone https://github.com/Arun2517/MacPulse.git
cd MacPulse
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Optional Temperature Monitoring

Install macmon:

```bash
brew install macmon
```

If supported by your installed version, start its metrics endpoint:

```bash
macmon serve --host 127.0.0.1 --port 9090
```

Temperature monitoring depends on sensor availability, macOS permissions, and macmon support.

### 6. Start MacPulse

```bash
uvicorn server:app --host 0.0.0.0 --port 8765
```

Open the dashboard locally:

```text
http://127.0.0.1:8765
```

### 7. Connect Your Smartphone

Find your Mac's local IP address:

```bash
ipconfig getifaddr en0
```

Open Chrome on your Android device:

```text
http://YOUR_MAC_IP:8765
```

For example:

```text
http://10.11.226.90:8765
```

**Network note:** Both devices must be able to communicate over the same network. Some campus and public Wi-Fi networks enable client isolation, preventing connected devices from accessing each other. A personal hotspot or compatible home router is an alternative.

## 🔌 API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Dashboard interface |
| `/api/info` | Basic system information |
| `/ws` | Real-time WebSocket connection |

## 🔐 Security

MacPulse is designed primarily for local-network monitoring.

- Do not expose the development server directly to the public internet.
- Avoid router port forwarding.
- Use trusted networks.
- Remember that binding to `0.0.0.0` allows access through available network interfaces.
- Apply firewall restrictions where appropriate.
- Consider authentication before enabling access on shared networks.

## 🗺️ Development Roadmap

MacPulse is an evolving project. The following features are planned for future releases.

### Version 1.1 — Dashboard Improvements

- [ ] Automatic WebSocket reconnection.
- [ ] Enhanced mobile responsiveness.
- [ ] Improved real-time charts.
- [ ] Configurable refresh intervals.
- [ ] Connection status indicators.
- [ ] Full-screen monitoring mode.

### Version 1.2 — Advanced Hardware Monitoring

- [ ] GPU utilization monitoring.
- [ ] CPU frequency and power metrics.
- [ ] Memory pressure monitoring.
- [ ] Battery health and cycle count, where accessible.
- [ ] Advanced disk I/O monitoring.
- [ ] Additional thermal sensor information.

### Version 1.3 — Historical Analytics

- [ ] Persistent performance history.
- [ ] Long-term CPU and memory graphs.
- [ ] Network usage history.
- [ ] CSV data export.
- [ ] Performance trend analysis.
- [ ] Customizable monitoring intervals.

### Version 2.0 — Smart Monitoring Platform

- [ ] Multiple device monitoring.
- [ ] Customizable dashboard widgets.
- [ ] Threshold-based alerts.
- [ ] Performance notifications.
- [ ] System health reports.
- [ ] Secure remote monitoring.
- [ ] Authentication and access control.

*Roadmap items are planned features and may change during development.*

## 🤝 Contributing

Contributions, suggestions, and feature requests are welcome!

1. Fork this repository.
2. Create a feature branch.
3. Implement your changes.
4. Test your implementation.
5. Submit a pull request.

For major changes, please open an issue first to discuss your proposal.

## 🐛 Issues and Feature Requests

Found a bug or have an idea for a new feature?

Open an issue in the GitHub repository with relevant details, steps to reproduce, hardware configuration, and screenshots where applicable.

## 📜 License

This project is intended to be released under the **MIT License**.

See [LICENSE](LICENSE) for details.

---

## 👨‍💻 Author

### G Arun

**Research Associate | Computer Science & Engineering | Artificial Intelligence & Machine Learning**

Interested in system engineering, artificial intelligence, machine learning, software development, hardware experimentation, and research-oriented technology projects.

[![GitHub](https://img.shields.io/badge/GitHub-Arun2517-181717?style=for-the-badge&logo=github)](https://github.com/Arun2517)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-G%20Arun-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/g-arun-511649213/)

- **GitHub:** [Arun2517](https://github.com/Arun2517)
- **LinkedIn:** [G Arun](https://www.linkedin.com/in/g-arun-511649213/)

---

**MacPulse — Your Mac. Your Metrics. Your Dashboard.**

*Built with curiosity and a passion for technology. ❤️*
