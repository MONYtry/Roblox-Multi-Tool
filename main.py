from robloxScan import getRobloxProcess, getRobloxHandles
import wmi
import ctypes
from ctypes import wintypes
from singleTon import CloseHandle,test
from robloxLogin import login

def closeDuplicateHandle(handle):
    if handle:
        if CloseHandle(handle):
            print("[+] Duplicate Handle geschlossen")
        else:
            print("[-] Fehler:", ctypes.get_last_error())



def main():
    print("--- Roblox Multi-Tool ---")
    print("1: Close SingleTon-Event")
    print("2: Login to Account")
    
    choice = input("Auswahl: ")

    while True:
        if choice == "1":
            f = wmi.WMI()
            getRobloxProcess(f.Win32_Process())
            test()
        if choice == "2":
            login()

main()