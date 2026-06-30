SECTOR_SIZE = 4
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