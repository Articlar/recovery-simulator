import os

from filesystem import (
    list_files,
    delete_file,
    recover_file,
)

from recovery import recover_all

from disk import dump_disk

from disk_builder import build_demo_disk

DISK_PATH = "test_files/fake_disk.img"

def pause():
    input("\nPress Enter to continue...")


def print_menu():
    print("\n" + "=" * 45)
    print("      Disk Recovery Simulator")
    print("=" * 45)
    print("1. Build demo disk")
    print("2. List filesystem")
    print("3. Delete file")
    print("4. Recover metadata")
    print("5. Scan & carve deleted files")
    print("6. Dump disk sectors")
    print("7. Exit")


def main():

    os.makedirs("recovered", exist_ok=True)
    os.makedirs("test_files", exist_ok=True)

    while True:

        print_menu()

        choice = input("\nSelect option: ")

        if choice == "1":

            build_demo_disk(DISK_PATH)

            pause()

        elif choice == "2":

            print("\nCurrent filesystem:\n")
            list_files()

            pause()

        elif choice == "3":

            filename = input("Filename to delete: ")

            delete_file(filename)

            pause()

        elif choice == "4":

            filename = input("Filename to restore metadata: ")

            recover_file(filename)

            pause()

        elif choice == "5":

            print()

            recover_all(DISK_PATH)

            pause()

        elif choice == "6":

            print()

            dump_disk(DISK_PATH)

            pause()

        elif choice == "7":

            print("\nGoodbye!")

            break

        else:

            print("\nInvalid option.")

            pause()


if __name__ == "__main__":
    main()
