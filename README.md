# 🔄 MAC Changer

A lightweight **Python 3** command-line utility for **Linux** that updates the MAC address of a specified network interface, validates the requested MAC format, and verifies that the change took effect.

---

## ✨ What It Does

* **Validates MAC Input:** Checks that the target MAC address follows the `xx:xx:xx:xx:xx:xx` hexadecimal format before making changes.
* **Reads Current MAC:** Queries `ifconfig` for the target interface to display its current MAC address before and after updating.
* **Updates Hardware Address:** Takes the network interface down, sets the new hardware (`ether`) address via `ifconfig`, and brings the interface back up.
* **Confirms Result:** Re-checks the interface's MAC address and reports whether the change succeeded.

---

## 🛠️ Requirements

* **🐍 Python:** Python 3
* **🐧 Operating System:** Linux with `ifconfig` available
* **🔐 Permissions:** Root / `sudo` privileges
* **📦 Dependencies:** None outside the Python standard library (`subprocess`, `argparse`, `re`)

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

Run the script with `sudo` and pass both a network interface (`-i` / `--interface`) and a new MAC address (`-m` / `--mac`):

```bash
sudo python3 mac_changer.py -i eth0 -m 00:11:22:33:44:55
```

| Flag | Option | Description |
| :--- | :--- | :--- |
| 🌐 `-i` | `--interface` | Target network interface (for example, `eth0`) |
| 🏷️ `-m` | `--mac` | New MAC address formatted as `xx:xx:xx:xx:xx:xx` |

---

## 📝 Notes

* ⚠️ **Root Required:** Must be executed with `sudo` / root privileges so `ifconfig` can modify the network interface.
* 🖥️ **Linux Only:** Relies on Linux `ifconfig` commands (`down`, `hw ether`, `up`).
* ✅ **Format Enforcement:** Rejects invalid MAC address formats before attempting to change the interface.