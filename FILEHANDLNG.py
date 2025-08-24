
def read_and_modify_file():
    # Ask user for the input filename
    input_file = input("Enter the name of the file to read: ").strip()
    
    try:
        # Try to open the file for reading
        with open(input_file, "r") as infile:
            content = infile.read()
        
        # Modify the content (e.g., make it uppercase)
        modified_content = content.upper()
        
        # Write the modified content to a new file
        output_file = "modified_" + input_file
        with open(output_file, "w") as outfile:
            outfile.write(modified_content)
        
        print(f"✅ File processed successfully! Modified file saved as '{output_file}'.")
    
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"❌ Error: You don't have permission to read '{input_file}'.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# Run the program
if __name__ == "__main__":
    read_and_modify_file()
