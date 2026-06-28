def main():
    with open("test_files/hello.txt", "rb") as file:
        data = file.read()

    print("RAW BYTES:")
    print(data)

    print("\nAS INTEGER LIST:")
    print(list(data))

    print("\nHEX VIEW:")
    print(data.hex(" "))

def sectors():
    SIZE = 4 #Sector sizes
    with open("test_files/fake_disk.img", "wb") as file:
        data = b"ABCDEFGHIJKLMNOP"
        for i in range(0, len(data), 4):
            file.write(data[i:i+4])
if __name__ == "__main__":
    main()
    sectors()
