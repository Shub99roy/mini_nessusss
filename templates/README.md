# 🛡️ Mini-Nessus Lite: Real-Time Cyber Reconnaissance Tool

![GitHub release (latest SemVer)](https://img.shields.io/github/v/release/your-username/mini-nessus-scanner?style=for-the-badge&logo=flask&color=00FF41)
![Python version](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

---

## 📝 Project Overview

**Mini-Nessus Lite** is a proof-of-concept web application designed to demonstrate real-time network and web vulnerability scanning using an engaging, **Cyberpunk/Hacker Terminal** user interface.

Built with **Flask** and **Flask-SocketIO**, this tool provides a secure environment to run standard security tools like **Nmap** (for network reconnaissance) and **Nikto** (for web server auditing) against authorized targets, displaying the scan progress in a dynamic, stream-of-consciousness console.

---

## ✨ Key Features

* **Real-Time Streaming Terminal:** Uses **WebSockets (Flask-SocketIO)** to stream scan logs directly from the backend to the browser, creating an immersive, real-time "hacking" experience.
* **Integrated Scanning Engines:** Leverages industry-standard tools for professional-grade results:
    * **Nmap:** Fast port scanning and service version detection.
    * **Nikto:** Comprehensive web server and application vulnerability checks.
* **Immersive UI/UX:** A dedicated CSS/JS theme featuring **CRT scanlines**, **glitching headers**, and **Matrix rain** for a visually striking aesthetic.
* **Detailed Reporting:** Presents a clean, aggregated final report with separated network and web findings.

---

## 📸 Screenshots

A picture is worth a thousand lines of code.

### 1. **System Initialization (Home)**
The user interface for target selection and scan protocol initiation.

![Home Screen](assets/home.png)

### 2. **Live Scanning Terminal (In Progress)**
Watching the scan output stream in real-time via WebSockets with the signature "hacker" visual effects.

![Terminal Screen](assets/search.png)

### 3. **Diagnostic Report (Results)**
The final breakdown of open ports, services, and web vulnerabilities.

![Report Screen](assets/result.png)

---

## 🚀 Installation & Setup

### Prerequisites

You must have the following tools installed and accessible from your system's PATH:

1.  **Python 3.x**
2.  **Nmap** (`sudo apt install nmap` or equivalent)
3.  **Nikto** (`sudo apt install nikto` or equivalent)

### Steps

1.  **Clone the Repository:**
    ```bash
    git clone
    cd mini-nessus-scanner
    ```

2.  **Install Python Dependencies:**
    This project requires **Flask-SocketIO** and the asynchronous library **`eventlet`** to handle real-time concurrency.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Application:**
    ```bash
    python app.py
    ```

The application will start on `http://127.0.0.1:5000`.

---

## ⚙️ Usage

1.  **Access:** Open your browser and navigate to `http://127.0.0.1:5000`.
2.  **Input Target:** Enter a valid IP address or domain. **Use only authorized targets** like `scanme.nmap.org` or your own local hosts.
3.  **Select Protocol:**
    * `PROTOCOL_A (QUICK)`: Runs Nmap only (fast port scan).
    * `PROTOCOL_B (DEEP_AUDIT)`: Runs Nmap, followed by a deeper Nikto web vulnerability scan.
4.  **Execute:** Click **"EXECUTE SEQUENCE"**.
5.  **Monitor:** The terminal screen will open, and logs will stream in live.
6.  **Review:** Once complete, the browser will automatically redirect you to the final `DIAGNOSTIC_REPORT`.

> **Safety Warning:** This tool executes real scanning utilities. Only scan targets for which you have explicit, written permission. Unauthorized scanning is illegal.