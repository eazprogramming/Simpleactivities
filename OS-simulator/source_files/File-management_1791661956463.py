def file_management():
    files = {}

    while True:
        print("\n===== FILE MANAGEMENT =====")
        print("1. Create File")
        print("2. Read File")
        print("3. Delete File")
        print("4. Rename File")
        print("5. List Files")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter file name: ")

            if name in files:
                print("File already exists!")
            else:
                content = input("Enter file content: ")
                files[name] = content
                print("File created successfully!")

        elif choice == "2":
            name = input("Enter file name to read: ")

            if name in files:
                print("\nFile Content:")
                print(files[name])
            else:
                print("File not found!")

        elif choice == "3":
            name = input("Enter file name to delete: ")

            if name in files:
                del files[name]
                print("File deleted successfully!")
            else:
                print("File not found!")

        elif choice == "4":
            old_name = input("Enter current file name: ")

            if old_name in files:
                new_name = input("Enter new file name: ")

                if new_name in files:
                    print("The new file name already exists!")
                else:
                    files[new_name] = files.pop(old_name)
                    print("File renamed successfully!")
            else:
                print("File not found!")

        elif choice == "5":
            if files:
                print("\n===== FILE LIST =====")
                for name in files:
                    print(name)
            else:
                print("No files available.")

        elif choice == "6":
            print("Exiting File Management...")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the function
file_management()