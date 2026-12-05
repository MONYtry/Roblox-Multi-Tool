# 🎮 Roblox Multi-Tool 
<p align="center">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=windows,vscode,github,py"/>
  </a>
</p>

A Python-based Windows tool that allows you to run multiple Roblox game instances simultaneously, automate account creation, and log into Roblox accounts.
I originally created this project because I wanted to AFK in multiple Roblox games at the same time without having to constantly switch between accounts or manually manage multiple clients.
After spending around 10 hours developing it, I managed to build a multi-purpose tool that combines Roblox instance management, account automation, and Windows process handling.

---

## ✨ Features

- 🎮 **Multiple Roblox Instances** – Run multiple Roblox game clients simultaneously.
- 🔓 **Singleton Management** – Automatically finds and handles the Roblox singleton event to enable multiple instances.
- 🔐 **Automated Login** – Log into Roblox accounts using Selenium browser automation.
- 🎫 **Automated Account Creation** – Automatically register new Roblox accounts.
- 🔍 **Process Detection** – Scan running Windows processes and identify Roblox instances.
- 📊 **Process Monitoring** – Display CPU and RAM usage of individual processes.
- ⚙️ **Windows API Integration** – Interact directly with Windows system handles and processes.
- 🖥️ **Console-Based Interface** – Simple menu system to access the different tools.

---

## 📂 Repository Structure

| File | Description |
|---|---|
| `main.py` | Main entry point and console menu |
| `robloxScan.py` | Detects Roblox processes and handles |
| `singleTon.py` | Searches for and handles the Roblox singleton event |
| `winConfig.py` | Windows API structures and configurations |
| `robloxLogin.py` | Automates Roblox account login using Selenium |
| `robloxRegistration.py` | Automates Roblox account registration |
| `processInfo.py` | Retrieves CPU and RAM usage |
| `systemScan.py` | Scans running Windows processes |

---

## 🛠️ Technologies Used

This project is built almost entirely with Python 3.

**External Libraries:**
- `Selenium` – Browser automation for login and registration.
- `WMI` – Windows process management and information.
- `psutil` – Process monitoring and system resource usage.

**Python Standard Libraries:**
- `ctypes` – Accessing native Windows APIs.
- `ctypes.wintypes` – Windows-specific data types.
- `os` – Operating system interaction.
- `time` – Timing and delays.

---

## ⚙️ How It Works

### 1. Multiple Roblox Instances
The tool scans running Roblox processes and searches for the handles associated with the Roblox singleton event.

It then attempts to close the relevant handle, allowing additional Roblox clients to be started.

### 2. Automated Login
Using Selenium, the tool controls a Chrome browser to automate the Roblox login process.

### 3. Automated Registration
The registration module automates the process of creating new Roblox accounts through browser interaction.

### 4. Process Monitoring
The tool uses WMI and psutil to identify running processes and retrieve their resource usage.

---

## 📋 Requirements

- Windows 10 / Windows 11
- Python 3.x
- Google Chrome
- Internet connection

**Note:** This project is designed specifically for Windows because it relies on Windows APIs and process handles.

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/MONYtry/Roblox-Multi-Tool.git
```

2. Navigate into the project directory:

```bash
cd Roblox-Multi-Tool
```

3. Install the required dependencies:

```bash
pip install selenium wmi psutil
```

4. Start the application:

```bash
python main.py
```

Selenium Manager can automatically manage the required ChromeDriver in most current Selenium setups.

---

## 🖥️ Platform Compatibility

| Platform | Supported |
|---|---|
| Windows 10 | ✅ |
| Windows 11 | ✅ |
| Linux | ❌ |
| macOS | ❌ |

---

## Showcase
<img src="/images/main.png" alt="Terminal">

## ⚠️ Disclaimer

This project is intended for educational purposes and personal use.

Roblox may change its client behavior, website structure, or security mechanisms at any time. Consequently, some features may stop working after updates.

Use account automation responsibly and follow Roblox's Terms of Use.

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/MONYtry">MONY</a>
</p>
