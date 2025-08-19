def modify_content(content):
    # Example modification: convert content to uppercase
    return content.upper()

def main():
    filename = input("Enter the name of the file to read: ")

    try:
        with open(filename, 'r') as infile:
            content = infile.read()
            print("File read successfully.")
            
        modified_content = modify_content(content)
        new_filename = f"modified_{filename}"

        with open(new_filename, 'w') as outfile:
            outfile.write(modified_content)
            print(f"Modified content written to '{new_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except IOError:
        print(f"Error: Could not read from or write to the file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
