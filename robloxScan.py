import os 
from processInfo import getProcessUsage
from winConfig import SYSTEM_HANDLE_TABLE_ENTRY_INFO_EX, SYSTEM_HANDLE_INFORMATION_EX
import ctypes

RobloxInstances = []

def getRobloxProcess(list):
    for process in list:
        if (process.Name.startswith("RobloxPlayer")):
            RobloxInstances.append({
                "name": process.Name,
                "pid": process.ProcessId
            })

    if len(RobloxInstances) == 0:
        print("Roblox wasn't found")
    else:
        displayResults()

def displayResults():
    os.system("cls")
    print("--- Results ---")
    if (len(RobloxInstances) == 0):
        print("Sorry but we couldn't find any Roblox-Instances")
        return
    
    for i in range(len(RobloxInstances)):
        print("Process PID")
        print(f"[#{i}] {RobloxInstances[i]['name']} {RobloxInstances[i]['pid']}")
        print(f"↳ {getProcessUsage(RobloxInstances[i]['pid'])}")


def getRobloxHandles(buffer, pid):
    header = SYSTEM_HANDLE_INFORMATION_EX.from_buffer(buffer)

    count = header.NumberOfHandles
    print(f"Total Handle-Count {count}")
    entries_offset = 2 * ctypes.sizeof(ctypes.c_size_t)
    EntryArray = SYSTEM_HANDLE_TABLE_ENTRY_INFO_EX * count
    hanldes = EntryArray.from_buffer(buffer, entries_offset)
    roblox_handles = []

    for handle in hanldes:
        if handle.UniqueProcessId == pid:
            roblox_handles.append({
                "handle": handle.HandleValue,
                "type": handle.ObjectTypeIndex,
                "access": handle.GrantedAccess
            })
    print(f"Roblox Handles {len(roblox_handles)}")

    for handle in roblox_handles[:20]:
        print(
            f"Handle: {handle['handle']:#x} | "
            f"Type: {handle['type']} | "
            f"Access: {handle['access']:#x}"
        )
    return roblox_handles