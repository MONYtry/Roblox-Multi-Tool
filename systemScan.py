import wmi

f = wmi.WMI()
def scanAll():
    for process in f.Win32_Process():
        print(f"{process.ProcessId:<10} {process.Name}")