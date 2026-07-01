import os
from disk import SECTOR_SIZE

def pad(data):
    return data.ljust(SECTOR_SIZE, b"\x00")

def build_demo_disk(path):
    print("\n[+] Building demo disk...\n")

    os.makedirs(os.path.dirname(path), exist_ok=True)

    # Sample file contents (simulated binary data)
    files = [
        b"NOTES_DATA_123456",
        b"\xFF\xD8\xFFJPEG_IMAGE_DATA_XXXX\xFF\xD9",
        b"PKZIP_ARCHIVE_DATA_XXXXPK",
    ]

    # Convert file data into sector chunks
    disk_data = b""

    for file_data in files:
        for i in range(0, len(file_data), SECTOR_SIZE):
            chunk = file_data[i:i + SECTOR_SIZE]
            disk_data += pad(chunk)

    # Write full disk image
    with open(path, "wb") as f:
        f.write(disk_data)

    print(f"[+] Fake disk created at: {path}")
    print(f"[+] Total size: {len(disk_data)} bytes")
    print(f"[+] Sectors: {len(disk_data) // SECTOR_SIZE}\n")