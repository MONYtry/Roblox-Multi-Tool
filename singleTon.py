from winConfig import (
    OBJ_NAME_INFORMATION,
    NtQueryObject,
    UNICODE_STRING,
    PROCESS_DUP_HANDLE,
    OpenProcess,kernel32,
    DuplicateHandle,
    DUPLICATE_SAME_ACCESS,
    CloseHandle,
    SYSTEM_HANDLE_INFORMATION_EX,
    SYSTEM_HANDLE_TABLE_ENTRY_INFO_EX,ctypes,wintypes)

from robloxScan import getRobloxHandles,RobloxInstances

def closeDuplicateHandle(handle):
    if handle:
        if CloseHandle(handle):
            print("[+] Duplicate Handle geschlossen")
        else:
            print("[-] Fehler:", ctypes.get_last_error())
            
def scanSingleton(pid, roblox_handles):
    if pid is None:
        print("PID wasn't given, abort mission!")
        return
    if roblox_handles is None:
        print("roblox_handles wasn't given, abort mission!")
        return
    
    pid = int(pid)
    process = OpenProcess(PROCESS_DUP_HANDLE, False, pid)

    if not process:
        print("OpenProcess failed:", ctypes.get_last_error())
        return

    current_process = kernel32.GetCurrentProcess()

    try:
        for item in roblox_handles:
            duplicated = wintypes.HANDLE()

            success = DuplicateHandle(
                process,
                wintypes.HANDLE(item["handle"]),
                current_process,
                ctypes.byref(duplicated),
                0,
                False,
                DUPLICATE_SAME_ACCESS
            )

            if not success:
                continue

            try:
                name = getObjectName(duplicated)

                if name and "ROBLOX_singletonEvent" in name:
                    print("FOUND:", name)
                    print("Original Handle:", hex(item["handle"]))
                    DUPLICATE_CLOSE_SOURCE = 0x00000001

                    # Schließt den Handle im Roblox-Prozess selbst
                    if DuplicateHandle(
                        process,
                        wintypes.HANDLE(item["handle"]),
                        None,
                        None,
                        0,
                        False,
                        DUPLICATE_CLOSE_SOURCE
                    ):
                        print("[+] Singleton geschlossen")
                    else:
                        print("[-] Fehler:", ctypes.get_last_error())
            finally:
                CloseHandle(duplicated)

    finally:
        CloseHandle(process)

def test():
        
    ntdll = ctypes.WinDLL("ntdll.dll")

    NtQuerySystemInformation = ntdll.NtQuerySystemInformation

    NtQuerySystemInformation.argtypes = [
        wintypes.ULONG,
        wintypes.LPVOID,
        wintypes.ULONG,
        ctypes.POINTER(wintypes.ULONG)
    ]

    NtQuerySystemInformation.restype = wintypes.LONG
    SystemHandleInformation = 64
    
    # Größen-Begrenzung
    buffer_size = 16 * 1024 * 1024
    
    # Erstellt den Buffer mit der oben erstellten Größe
    buffer = ctypes.create_string_buffer(buffer_size)

    # Rückgabe-Wert
    return_length = wintypes.ULONG(0)
    status = NtQuerySystemInformation(SystemHandleInformation, buffer, buffer_size,ctypes.byref(return_length))
        
    # Bei SystemHandleInformation stehen die ersten 4 Bytes für NumberOfHandles.
    handle_count = ctypes.c_size_t.from_buffer(buffer).value

    print("--- Info ---")
    print(f"NTSTATUS: 0x{status & 0xFFFFFFFF:08X}")
    print(f"Buffer Size: {buffer_size} Bytes")
    print(f"Return Length: {return_length.value} Bytes")
    print(f"Total Handle-Count {handle_count}")
    print("Entry Size:", ctypes.sizeof(SYSTEM_HANDLE_TABLE_ENTRY_INFO_EX))
    print("Header Size:", ctypes.sizeof(SYSTEM_HANDLE_INFORMATION_EX))

    if status == 0:
        print("Successfully retrieved system handle information!")
        # -1 um das letzte Element zu nutzen
        pid = RobloxInstances[-1]['pid']

        handles = getRobloxHandles(buffer,pid)
        scanSingleton(pid,handles)
    else:
        print("Query failed!")



def getObjectName(handle):
    size = 4096

    for _ in range(3):
        # Speicher reservieren
        buffer = ctypes.create_string_buffer(size)
        return_length = wintypes.ULONG()
        # Windows-API abrufen
        # Handle = untersuchende Handle
        # Infomation über den Namen des Objektes
        # Buffer = größe für die Antwort
        # Size = größe der Abfrage
        # return_lenght = Rückgabe wert 
        status = NtQueryObject(handle, OBJ_NAME_INFORMATION, buffer, size, ctypes.byref(return_length))

        if status == 0:
            # Macht aus dem UNICODE-String eine Variable
            info = UNICODE_STRING.from_buffer(buffer)

            if info.Buffer and info.Length:
                # Rechnet bytes in UTF-16 um
                # WSTRING_AT liest Text aus Speicher
                return ctypes.wstring_at(info.Buffer,info.Length // 2)
            return None
        
        # Falls Buffer zu klein ist
        if return_length.value > size:
            size = return_length.value + 1024
        else:
            size *= 2

    return None
