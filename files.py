# File Handling Assignment

# Step 1: Ask the user for the filename
filename = input("Enter the filename to read (e.g., input.txt): ")

try:
    # Step 2: Open the file safely
    with open(filename, "r") as infile:
        text = infile.read()   # Read all the contents of the file
    
    # Step 3: Count the number of words
    words = text.split()        
    word_count = len(words)     
    
    # Step 4: Convert the text to uppercase
    text_upper = text.upper()
    
    # Step 5: Write the processed text and word count to output.txt
    with open("output.txt", "w") as outfile:
        outfile.write("----- PROCESSED TEXT -----\n")
        outfile.write(text_upper + "\n\n")
        outfile.write(f"Word Count: {word_count}\n")
    
    # Step 6: Print success message
    print("✅ Success! Processed file has been saved as output.txt")

# Step 7: Error Handling (if file not found or can't be read)
except FileNotFoundError:
    print("❌ Error: The file you entered does not exist.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
