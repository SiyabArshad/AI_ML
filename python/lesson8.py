#FILE HANDLING
# Writing to a file
with open("example.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is a sample file.\n")
# Reading from a file
with open("example.txt", "r") as file:
    content = file.read()
    print("File content:\n", content)
# Appending to a file
with open("example.txt", "a") as file:
    file.write("Appending a new line.\n")
# Reading line by line
with open("example.txt", "r") as file:
    for line in file:
        print("Line:", line.strip())
# Checking if file exists
import os
if os.path.exists("example.txt"):
    print("The file exists.")
else:
    print("The file does not exist.")
# Deleting a file
os.remove("example.txt")
print("File deleted.")
# Working with file paths
file_path = os.path.join("folder", "subfolder", "file.txt")
print("File path:", file_path)
# Getting file information
with open("temp.txt", "w") as file:
    file.write("Temporary file.")
print("File size:", os.path.getsize("temp.txt"), "bytes")
print("Absolute path:", os.path.abspath("temp.txt"))
# Clean up
os.remove("temp.txt")
# CONTEXT MANAGERS
with open("context_example.txt", "w") as file:
    file.write("Using context managers for file handling.\n")
with open("context_example.txt", "r") as file:
    print("Context manager file content:\n", file.read())
os.remove("context_example.txt")
# INTERVIEW QUESTIONS ON FILE HANDLING
# Q1: How do you handle exceptions while working with files?
try:
    with open("non_existent_file.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("Error: File not found.")
# Q2: What is the difference between 'r', 'w', 'a', and 'r+' modes in file handling?
print("'r' - Read mode, 'w' - Write mode (overwrites file), 'a' - Append mode, 'r+' - Read and write mode.")
# Q3: How can you read a large file without loading it entirely into memory?
with open("large_file.txt", "w") as file:
    for i in range(1000):
        file.write(f"Line {i}\n")
with open("large_file.txt", "r") as file:
    for line in file:
        print("Reading line:", line.strip())
os.remove("large_file.txt") 
# Q4: How do you ensure that a file is properly closed after its operations?
print("Using 'with' statement (context manager) ensures the file is properly closed after operations.")
# Q5: How can you get the current position of the file pointer?
with open("pointer_example.txt", "w+") as file:
    file.write("Hello, World!")
    position = file.tell()
    print("Current file pointer position:", position)
os.remove("pointer_example.txt")
# Q6: How do you move the file pointer to a specific position?
with open("seek_example.txt", "w+") as file:
    file.write("Hello, World!")
    file.seek(7)
    content = file.read()
    print("Content from position 7:", content)
os.remove("seek_example.txt")
# Q7: How can you read a file line by line?
with open("line_by_line.txt", "w") as file:
    file.write("Line 1\nLine 2\nLine 3\n")
with open("line_by_line.txt", "r") as file:
    for line in file:
        print("Line:", line.strip())
os.remove("line_by_line.txt")
# Q8: How do you write multiple lines to a file at once?
with open("multiple_lines.txt", "w") as file:
    lines = ["First line\n", "Second line\n", "Third line\n"]
    file.writelines(lines)
with open("multiple_lines.txt", "r") as file:
    print("Multiple lines file content:\n", file.read())
os.remove("multiple_lines.txt")
# Q9: How can you check if a file is empty?
with open("empty_file.txt", "w") as file:
    pass
if os.path.getsize("empty_file.txt") == 0:
    print("The file is empty.")
os.remove("empty_file.txt")
# Q10: How do you copy the contents of one file to another?
with open("source_file.txt", "w") as source:
    source.write("This is the source file.\n")
with open("source_file.txt", "r") as source:
    with open("destination_file.txt", "w") as dest:
        dest.write(source.read())
with open("destination_file.txt", "r") as dest:
    print("Destination file content:\n", dest.read())
os.remove("source_file.txt")
os.remove("destination_file.txt")
