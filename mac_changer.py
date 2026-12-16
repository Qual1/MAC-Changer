#!/usr/bin/env python3

import subprocess
import argparse
import re


def get_arguments():
    parser = argparse.ArgumentParser(description="Change the MAC address of a network interface")
    parser.add_argument("-i", "--interface", dest="interface", required=True, help="Interface to change MAC address")
    parser.add_argument("-m", "--mac", dest="new_mac", required=True, help="New MAC address (format: xx:xx:xx:xx:xx:xx)")
    return parser.parse_args()


def is_valid_mac(mac):
    return bool(re.match(r"^([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}$", mac))


def get_current_mac(interface):
    try:
        ifconfig_result = subprocess.check_output(["ifconfig", interface], stderr=subprocess.DEVNULL)
        mac_search = re.search(r"\w\w:\w\w:\w\w:\w\w:\w\w:\w\w", ifconfig_result.decode())
        if mac_search:
            return mac_search.group(0)
    except subprocess.CalledProcessError:
        print(f"[-] Could not find interface: {interface}")
    return None


def change_mac(interface, new_mac):
    print(f"[+] Changing MAC address for {interface} to {new_mac}")
    subprocess.call(["ifconfig", interface, "down"])
    subprocess.call(["ifconfig", interface, "hw", "ether", new_mac])
    subprocess.call(["ifconfig", interface, "up"])


if __name__ == "__main__":
    options = get_arguments()

    if not is_valid_mac(options.new_mac):
        print("[-] Invalid MAC address format. Use xx:xx:xx:xx:xx:xx")
        exit(1)

    current_mac = get_current_mac(options.interface)
    if current_mac:
        print(f"[+] Current MAC address: {current_mac}")

    change_mac(options.interface, options.new_mac)

    current_mac = get_current_mac(options.interface)
    if current_mac == options.new_mac:
        print(f"[+] MAC address successfully changed to {current_mac}")
    else:
        print("[-] MAC address did not get changed.")
