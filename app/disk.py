from recovery import detect_file_type

SECTOR_SIZE = 4

def get_disk_size(path):
    with open(path, "rb") as file:
        file.seek(0, 2)  # move to end
        return file.tell()


def get_sector_count(path):
    return get_disk_size(path) // SECTOR_SIZE


def read_sector(file, sector_number):
    offset = sector_number * SECTOR_SIZE
    file.seek(offset)
    return file.read(SECTOR_SIZE)


def write_sector(file, sector_number, data):
    offset = sector_number * SECTOR_SIZE
    file.seek(offset)

    if len(data) < SECTOR_SIZE:
        data = data.ljust(SECTOR_SIZE, b"\x00")

    file.write(data)


def dump_disk(path, max_sectors=None):
    total = get_sector_count(path)

    if max_sectors is not None:
        total = min(total, max_sectors)

    with open(path, "rb") as file:
        for i in range(total):
            data = read_sector(file, i)
            print(f"Sector {i:03}: {data}")