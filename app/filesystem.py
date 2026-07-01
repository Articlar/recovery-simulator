from disk import read_sector, write_sector, SECTOR_SIZE

# Simulated file table with different types of file
file_table = [
    {
        "name": "notes.txt",
        "start_sector": 0,
        "num_sectors": 2,
        "deleted": False
    },
    {
        "name": "photo.jpg",
        "start_sector": 2,
        "num_sectors": 3,
        "deleted": True
    },
    {
        "name": "archive.zip",
        "start_sector": 5,
        "num_sectors": 2,
        "deleted": False
    }
]

def list_files():
    print("\nFILESYSTEM CONTENTS:")
    print("-" * 40)

    for f in file_table:
        status = "DELETED" if f["deleted"] else "ACTIVE"
        print(f"{f['name']} | start={f['start_sector']} | sectors={f['num_sectors']} | {status}")

def delete_file(filename):
    for f in file_table:
        if f["name"] == filename:
            f["deleted"] = True
            print(f"[+] {filename} marked as deleted")
            return

    print("[-] File not found")

def recover_file(filename):
    for f in file_table:
        if f["name"] == filename:
            if not f["deleted"]:
                print(f"[-] {filename} is not deleted")
                return

            f["deleted"] = False
            print(f"[+] {filename} recovered (metadata restored)")
            return

    print("[-] File not found")

def read_file(file_entry, path):
    if file_entry["deleted"]:
        print("[-] Cannot read: file is deleted")
        return None

    data = b""

    with open(path, "rb") as file:
        for i in range(file_entry["num_sectors"]):
            sector = file_entry["start_sector"] + i
            data += read_sector(file, sector)

    return data


def write_file(file_entry, data, path):
    with open(path, "r+b") as file:
        for i in range(file_entry["num_sectors"]):
            start = i * SECTOR_SIZE
            chunk = data[start:start + SECTOR_SIZE]

            chunk = chunk.ljust(SECTOR_SIZE, b"\x00")

            sector = file_entry["start_sector"] + i
            write_sector(file, sector, chunk)