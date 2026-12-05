from robloxScan import getRobloxProcess
import wmi
from singleTon import test
from robloxLogin import login
from robloxRegistration import register

RED = "\033[91m"
WHITE = "\033[97m"
RESET = "\033[0m"

options = []
options.append({"typ": "SingleTon-Event", "description": "Close the SingleTon-Event and launch Roblox-Client without limits!", "key": "1"})
options.append({"typ": "Login-Account", "description": "Log into an account", "key": "2"})
options.append({"typ": "Register-Account", "description": "Register a optionsw account with ease", "key": "3"})



header = """
                                                                    
  ▄▄▄▄▄▄               ▄▄                      ▄▄▄▄▄▄▄           ▄▄ 
 █▀██▀▀▀█▄        █▄    ██                    █▀▀██▀▀▀▀           ██
   ██▄▄▄█▀        ██    ██                       ██               ██
   ██▀▀█▄   ▄███▄ ████▄ ██ ▄███▄▀██ ██▀          ██   ▄███▄ ▄███▄ ██
 ▄ ██  ██   ██ ██ ██ ██ ██ ██ ██  ███   ▀▀▀▀     ██   ██ ██ ██ ██ ██
 ▀██▀  ▀██▀▄▀███▀▄████▀▄██▄▀███▀▄██ ██▄          ▀██▄▄▀███▀▄▀███▀▄██                                
"""
author = f"""{RED}                         
██▄  ▄██  ▄▄▄  ▄▄▄▄  ▄▄▄▄▄   ▄▄▄▄  ▄▄ ▄▄   ██▄  ▄██ ▄████▄ ███  ██ ██  ██ ▄▄▄▄▄▄ ▄▄▄▄  ▄▄ ▄▄   
██ ▀▀ ██ ██▀██ ██▀██ ██▄▄    ██▄██ ▀███▀   ██ ▀▀ ██ ██  ██ ██ ▀▄██  ▀██▀    ██   ██▄█▄ ▀███▀   
██    ██ ██▀██ ████▀ ██▄▄▄   ██▄█▀   █     ██    ██ ▀████▀ ██   ██   ██     ██   ██ ██   █     

Source-Code: github/monytry {RESET}                                                                                            
"""

def main():
    print(f"{header}\n{author}")
    for i in range(len(options)):
        key = options[i]["key"]
        des = options[i]["description"]
        typ = options[i]["typ"]
        print(f"{key}. {typ}: {des}")
        

    choice = input("Auswahl: ")

    while True:
        if choice == "1":
            f = wmi.WMI()
            getRobloxProcess(f.Win32_Process())
            test()
            continue
        if choice == "2":
            login()
            continue
        if choice == "3":
            register()
            continue

main()