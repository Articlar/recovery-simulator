SECTOR_SIZE = 4 #Global variable for Sector size
def main():
    with open("test_files/hello.txt", "rb") as file:
        data = file.read()

    print("RAW BYTES:")
    print(data)

    print("\nAS INTEGER LIST:")
    print(list(data))

    print("\nHEX VIEW:")
    print(data.hex(" "))

def read_sector(file, sector_number):
    offset = sector_number * SECTOR_SIZE
    file.seek(offset)
    return file.read(SECTOR_SIZE)

def dump_disk(path):
    with open(path, "rb") as file:
        # Find the file size
        file.seek(0, 2)
        size = file.tell()

        num_sectors = size // SECTOR_SIZE

        file.seek(0)

        for i in range(num_sectors):
            data = read_sector(file, i)
            print(f"Sector {i}: {data}")
if __name__ == "__main__":
    main()

    print("\nDisk Scan")
    dump_disk("test_files/fake_disk.img")
