import os

# Set the working directory
os.chdir("C:/Users/Curious/Documents/PLP/FileHandling")

def file_read_write():
    try:
        with open("source.txt", "r") as infile:
            content = infile.read()

        modified_content = content.upper()  # You can change modification logic here

        with open("destination.txt", "w") as outfile:
            outfile.write(modified_content)

        print("✅ Modified content written to 'destination.txt'.")
    except FileNotFoundError:
        print("❌ Error: 'source.txt' not found.")
    except IOError as e:
        print(f"❌ I/O Error: {e}")

def error_handling_lab():
    filename = input("📄 Enter the filename to read: ")

    try:
        with open(filename, "r") as file:
            print("\n--- File Content ---")
            print(file.read())
    except FileNotFoundError:
        print("❌ Error: File not found.")
    except PermissionError:
        print("❌ Error: Permission denied.")
    except IOError as e:
        print(f"❌ I/O Error: {e}")

def main():
    print("Choose an option:")
    print("1. File Read & Write Challenge")
    print("2. Error Handling Lab")
    choice = input("Enter 1 or 2: ")

    if choice == "1":
        file_read_write()
    elif choice == "2":
        error_handling_lab()
    else:
        print("❌ Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()
