# MAC Changer

A Python 3 tool to change the MAC address of a network interface.

## Requirements

```
pip install -r requirements.txt
```

## Usage

```bash
sudo python3 mac_changer.py -i eth0 -m 00:11:22:33:44:55
```

| Argument | Description |
|---|---|
| `-i`, `--interface` | Network interface to change (e.g. `eth0`) |
| `-m`, `--mac` | New MAC address in `xx:xx:xx:xx:xx:xx` format |

## Notes

- Must be run as root (`sudo`)
- Linux only (uses `ifconfig`)
