from disk import read_sector, dump_disk
import filesystem
def main():
    with open("test_files/hello.txt", "rb") as file:
        data = file.read()

    print("RAW BYTES:")
    print(data)

    print("\nAS INTEGER LIST:")
    print(list(data))

    print("\nHEX VIEW:")
    print(data.hex(" "))
            
if __name__ == "__main__":
    print("\nDisk Scan")
    dump_disk("test_files/fake_disk.img")

    filesystem.list_files()
    filesystem.delete_file("notes.txt")

    filesystem.list_files()
