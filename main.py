def main():
    with open("test_files/hello.txt", "rb") as file:
        data = file.read()

    print(list(data))


if __name__ == "__main__":
    main()
