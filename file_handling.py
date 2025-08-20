#****************** Task3- Basic File Handling *******************


def find_and_replace(file_name, old_word, new_word):
    try:
        # Read file content 
        with open(file_name, 'r') as file:
            content = file.read()

        # Replace words 
        modified_content = content.replace(old_word, new_word)

        # Save modified content back to the file 
        with open(file_name, 'w') as file:
            file.write(modified_content)

        print("✅ Word replaced successfully!")

    except FileNotFoundError:
        print("❌ Error: The file was not found.")
    except IOError:
        print("⚠️ Error: There was a problem reading or writing the file.")
    except Exception as e:
        print(f"🚨 An unexpected error occurred: {e}")

# Example usage 
file_name = "sample.txt"    # Make sure this file exists in the same folder 
old_word = input("🔍 Enter the word to find: ")
new_word = input("✏️ Enter the replacement word: ")

find_and_replace(file_name, old_word, new_word)