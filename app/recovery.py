from disk import SECTOR_SIZE, get_sector_count
from signatures import FILE_SIGNATURES

def detect_file_type(data):
    for file_type, sig in FILE_SIGNATURES.items():
        if data.startswith(sig["start"]):
            return file_type
    return None

def scan_disk(path):
    found = []

    total_sectors = get_sector_count(path)

    with open(path, "rb") as file:
        for i in range(total_sectors):
            file.seek(i * SECTOR_SIZE)
            data = file.read(SECTOR_SIZE)

            file_type = detect_file_type(data)

            if file_type:
                print(f"[+] Found {file_type} at sector {i}")
                found.append((i, file_type))

    return found

def extract_file(path, start_sector, file_type):
    sig = FILE_SIGNATURES[file_type]
    data_out = b""

    total_sectors = get_sector_count(path)

    with open(path, "rb") as file:
        for i in range(start_sector, total_sectors):

            file.seek(i * SECTOR_SIZE)
            chunk = file.read(SECTOR_SIZE)

            data_out += chunk

            # stop condition: end signature found
            if sig["end"] in chunk:
                break

    return data_out

def save_file(data, file_type, index):
    filename = f"recovered/recovered_{index}{FILE_SIGNATURES[file_type]['extension']}"

    with open(filename, "wb") as f:
        f.write(data)

    print(f"[+] Saved {filename}")

def recover_all(path):
    print("\n[ RECOVERY MODE STARTED ]\n")

    found = scan_disk(path)

    if not found:
        print("[-] No recoverable files found")
        return

    print("\n[ Extracting Files ]\n")

    for idx, (sector, file_type) in enumerate(found):
        print(f"[*] Extracting {file_type} from sector {sector}")

        data = extract_file(path, sector, file_type)

        save_file(data, file_type, idx)

    print("\n[ RECOVERY COMPLETE ]")