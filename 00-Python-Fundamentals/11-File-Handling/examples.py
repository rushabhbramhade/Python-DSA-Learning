"""File handling: writing, reading, paths and cleanup."""

from pathlib import Path

# Keep the sample file next to this script.
path = Path(__file__).with_name("sample_notes.txt")

# Write (this replaces any existing content).
with open(path, "w", encoding="utf-8") as file:
    file.write("first line\n")
    file.write("second line\n")
    file.write("third line\n")

# Read the whole file.
with open(path, encoding="utf-8") as file:
    content = file.read()
print("content:")
print(content)

# Read line by line.
with open(path, encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.rstrip())

# Append without erasing.
with open(path, "a", encoding="utf-8") as file:
    file.write("fourth line\n")

print("exists:", path.exists())
print("size in bytes:", path.stat().st_size)

# Clean up so the repository stays tidy.
path.unlink()

# TODO: write a function that counts words in a file and test it.
