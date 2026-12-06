# 🚀 MacPulse

### Your Mac. Your Metrics. Your Dashboard.

\<p align="center">
&#x20; \<strong>A real-time macOS system monitoring dashboard accessible from your smartphone or any browser-enabled device.\</strong>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/macOS-Apple%20Silicon-lightgrey?logo=apple](https://img.shields.io/badge/macOS-Apple%20Silicon-lightgrey?logo=apple)" />
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python](https://img.shields.io/badge/Python-3.x-blue?logo=python)" />
&#x20; \<img src="[https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)" />
&#x20; \<img src="[https://img.shields.io/badge/Monitoring-Real--Time-00C7B7](https://img.shields.io/badge/Monitoring-Real--Time-00C7B7)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Active%20Development-success](https://img.shields.io/badge/Status-Active%20Development-success)" />
&#x20; \<img src="[https://img.shields.io/badge/License-MIT-green](https://img.shields.io/badge/License-MIT-green)" />
\</p>

---

## 📸 Dashboard Preview

\<p align="center">
&#x20; \<img src="screenshots/macpulse-dashboard.png" alt="MacPulse Real-Time Monitoring Dashboard" width="100%" />
\</p>

\<p align="center">
&#x20; \<em>MacPulse running on MacBook Air M2, accessed through a browser.\</em>
\</p>

## 🌟 About the Project

**MacPulse** is a lightweight, real-time system monitoring solution developed to transform an ordinary smartphone into a dedicated monitoring display for a MacBook.

The project provides a professional, Grafana-inspired dashboard that displays essential macOS performance metrics through a responsive web interface.

Powered by Python, FastAPI, WebSockets, and system monitoring libraries, MacPulse collects system information from the host Mac and streams it to connected devices over a local network.

The project was initially developed and tested using a **MacBook Air M2 and a Samsung Galaxy J2 Pro (2016)**, demonstrating how an older Android smartphone can be repurposed into a useful hardware-monitoring gadget.

No dedicated Android application is required. Simply open the dashboard in a mobile browser.

### 🎯 Project Goals

- Repurpose unused smartphones as system monitoring displays.
- Provide real-time visibility into MacBook performance.
- Build a lightweight and browser-accessible monitoring platform.
- Explore hardware monitoring and system telemetry on Apple Silicon.
- Keep monitoring data within the local network.

## ✨ Features

### System Overview

| Metric           | Description                                        |
| ---------------- | -------------------------------------------------- |
| CPU Utilization  | Real-time processor utilization                    |
| Memory Usage     | RAM utilization and available memory               |
| SSD Storage      | Disk space utilization                             |
| CPU Temperature  | Apple Silicon temperature readings where supported |
| Network Download | Current network receive rate                       |
| Network Upload   | Current network transmit rate                      |
| Battery          | Battery percentage and charging status             |
| Swap Usage       | Swap memory consumption                            |

### Additional Capabilities

- **Live Monitoring:** Continuous metric updates.
- **Performance History:** Recent CPU and memory usage charts.
- **Thermal Sensors:** CPU and GPU temperature readings when supported.
- **System Details:** Hostname, processor cores, system load, and update timestamp.
- **Responsive Dashboard:** Optimized for desktop and mobile browsers.
- **Local Network Access:** View MacBook metrics from another connected device.
- **Grafana-Inspired UI:** Dark interface with metric cards and performance charts.

## 🖥️ Tested Environment

| Component     | Configuration                |
| ------------- | ---------------------------- |
| Host Device   | MacBook Air M2               |
| Processor     | Apple Silicon                |
| Client Device | Samsung Galaxy J2 Pro (2016) |
| Backend       | Python + FastAPI             |
| Frontend      | HTML, CSS, JavaScript        |
| Communication | WebSockets                   |
| Network       | Local Wi-Fi / Mobile Hotspot |
| Browser       | Google Chrome                |

## 🏗️ Architecture

MacPulse follows a simple client-server architecture.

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

| Layer                   | Technology            |
| ----------------------- | --------------------- |
| Programming Language    | Python                |
| Backend Framework       | FastAPI               |
| System Monitoring       | psutil                |
| Temperature Integration | macmon                |
| Real-Time Communication | WebSockets            |
| Frontend                | HTML, CSS, JavaScript |
| Visualization           | JavaScript Charts     |

## 📁 Project Structure

```text
MacPulse/
│
├── server.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── screenshots/
│   └── macpulse-dashboard.png
│
└── static/
    └── index.html
```

## ⚙️ Installation and Setup

### 1. Requirements

- macOS system.
- Python 3 installed.
- Homebrew (recommended).
- Android smartphone or another browser-enabled device.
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

If supported by your installed version, start the metrics endpoint:

```bash
macmon serve --host 127.0.0.1 --port 9090
```

Temperature monitoring depends on sensor availability, macOS permissions, and macmon support.

### 6. Start MacPulse

```bash
uvicorn server:app --host 0.0.0.0 --port 8765
```

Open the dashboard on your Mac:

```text
http://127.0.0.1:8765
```

### 7. Access from Your Smartphone

Find your Mac's local IP:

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

**Network note:** Both devices must be able to communicate over the same local network. Some campus and public Wi-Fi networks enable client isolation, preventing connected devices from accessing one another. A personal hotspot or compatible home router is an alternative.

## 🔌 API Endpoints

| Endpoint    | Purpose                        |
| ----------- | ------------------------------ |
| `/`         | Dashboard interface            |
| `/api/info` | Basic system information       |
| `/ws`       | Real-time WebSocket connection |

## 🔐 Security

MacPulse is intended for local-network monitoring.

- Do not expose the development server directly to the public internet.
- Avoid router port forwarding.
- Use trusted networks.
- Remember that binding to `0.0.0.0` allows access through available network interfaces.
- Apply firewall restrictions where appropriate.
- Consider authentication before enabling access on shared networks.

## 🗺️ Development Roadmap

MacPulse is an evolving project. The following features are planned for future releases.

### 🔹 Version 1.1 — Dashboard Improvements

- [ ] Automatic WebSocket reconnection.
- [ ] Enhanced dashboard responsiveness.
- [ ] Improved real-time charts.
- [ ] Configurable metric refresh intervals.
- [ ] Better connection status indicators.
- [ ] Full-screen monitoring mode.

### 🔹 Version 1.2 — Advanced Hardware Monitoring

- [ ] GPU utilization monitoring.
- [ ] CPU frequency and power metrics.
- [ ] Memory pressure monitoring.
- [ ] Battery health and cycle count, where accessible.
- [ ] Advanced disk I/O monitoring.
- [ ] More detailed thermal sensor information.

### 🔹 Version 1.3 — Historical Analytics

- [ ] Persistent performance history.
- [ ] Long-term CPU and memory graphs.
- [ ] Network usage history.
- [ ] CSV export.
- [ ] Performance trend analysis.
- [ ] Customizable monitoring intervals.

### 🔹 Version 2.0 — Smart Monitoring Platform

- [ ] Multiple device monitoring.
- [ ] Customizable dashboard widgets.
- [ ] Threshold-based alerts.
- [ ] Performance notifications.
- [ ] System health reports.
- [ ] Secure remote monitoring.
- [ ] Optional authentication and access control.

*Roadmap features are planned and may change as development progresses.*

## 🤝 Contributing

Contributions and suggestions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Test your implementation.
5. Submit a pull request.

For major changes, open an issue first to discuss your proposal.

## 🐛 Bug Reports and Feature Requests

If you encounter an issue or have a feature suggestion, please open a GitHub issue.

Include relevant details such as:

- macOS version.
- Mac hardware configuration.
- Browser and client device.
- Steps to reproduce the issue.
- Screenshots or error messages.

## 📜 License

This project is intended to be released under the MIT License.

See [LICENSE](LICENSE) for details.

---

## 👨‍💻 Author

### G Arun

**Research Associate | Computer Science & Engineering | Artificial Intelligence & Machine Learning**

Interested in system engineering, artificial intelligence, machine learning, software development, hardware experimentation, and research-oriented technology projects.

\<p>   \<a href="[https://github.com/Arun2517](https://github.com/Arun2517)">     \<img src="[https://img.shields.io/badge/GitHub-Arun2517-181717?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Arun2517-181717?style=for-the-badge\&logo=github)" />   \</a>   \<a href="[https://www.linkedin.com/in/g-arun-511649213/](https://www.linkedin.com/in/g-arun-511649213/)">     \<img src="[https://img.shields.io/badge/LinkedIn-G%20Arun-0A66C2?style=for-the-badge&logo=linkedin](https://img.shields.io/badge/LinkedIn-G%20Arun-0A66C2?style=for-the-badge\&logo=linkedin)" />   \</a> \</p>

**GitHub:** [github.com/Arun2517](https://github.com/Arun2517)

**LinkedIn:** [linkedin.com/in/g-arun-511649213](https://www.linkedin.com/in/g-arun-511649213/)

---

\<p align="center">
&#x20; \<strong>MacPulse — Your Mac. Your Metrics. Your Dashboard.\</strong>
&#x20; \<br />
&#x20; Built with curiosity and a passion for technology. ❤️
\</p>

