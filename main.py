from robloxScan import getRobloxProcess, getRobloxHandles
import wmi
import ctypes
from ctypes import wintypes
from singleTon import CloseHandle,test


def closeDuplicateHandle(handle):
    if handle:
        if CloseHandle(handle):
            print("[+] Duplicate Handle geschlossen")
        else:
            print("[-] Fehler:", ctypes.get_last_error())



def main():
    print("--- Roblox Multi-Tool ---")
    f = wmi.WMI()
    getRobloxProcess(f.Win32_Process())
    test()

main()