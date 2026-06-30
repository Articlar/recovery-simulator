from disk import read_sector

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
        "num_sectors": 1,
        "deleted": True
    }
]

def list_files():
    for file in file_table:
        print(f"{file['name']} | Start: {file['start_sector']} | Sectors: {file['num_sectors']} | {'Deleted' if file['deleted'] else 'Active'}")

def delete_file(filename):
    for file in file_table:
        if file["name"] == filename:
            file["deleted"] = True
            print(f"{filename} marked as deleted")
            break
    else:
        print("File not found")

def recover_file(filename):
    for file in file_table:
        if file["name"] == filename:
            if file["deleted"] == True:
                file["deleted"] = False
                print(f"{filename} recovered successfully")
            else:
                print(f"{filename} is not deleted.")
            break
    else:
        print("File not found")

def read_file(file_entry, path):
    if file_entry["deleted"]:
        print("File is deleted, cannot read.")
        return

    data = b""

    with open(path, "rb") as file:
        for i in range(file_entry["num_sectors"]):
            sector = file_entry["start_sector"] + i
            data += read_sector(file, sector)

    return data