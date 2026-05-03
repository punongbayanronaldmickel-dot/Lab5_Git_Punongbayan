from pathlib import Path
import shutil

student_id = "TUPM-25-0707"
student_name = "Ronald Mickel Punongbayan"

# =========================
# SNIPPET 1: CREATE FILE
# =========================
documents_path = Path.home() / "Documents" / "Activity_5_Files"
documents_path.mkdir(parents=True, exist_ok=True)

file_path = documents_path / f"intro_{student_id}.txt"

file_path.write_text(
    f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!"
)

print(f"File created and text written at: {file_path}")


# =========================
# SNIPPET 2: READ FILE
# =========================
content = file_path.read_text()
print("\nFile Content:\n", content)


# =========================
# SNIPPET 3: APPEND FILE
# =========================
with file_path.open("a", encoding="utf-8") as f:
    f.write("\nThis is a new line.")

print(f"\nLine appended to: {file_path}")


# =========================
# SNIPPET 4: WRITE MULTIPLE LINES
# =========================
lines = ["Line 1", "Line 2", "Line 3"]

lines_file = documents_path / f"lines_{student_id}.txt"

with lines_file.open("w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Multiple lines written to: {lines_file}")


# =========================
# SNIPPET 5: READ LINE BY LINE
# =========================
with lines_file.open("r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())


# =========================
# SNIPPET 6: COUNT WORDS
# =========================
text = lines_file.read_text()
word_count = len(text.split())

print(f"\n{student_name} (ID: {student_id}) - Word count: {word_count}")


# =========================
# SNIPPET 7: COPY FILE
# =========================
copy_file = documents_path / f"intro_copy_{student_id}.txt"

shutil.copy(file_path, copy_file)

print(f"File copied successfully to: {copy_file.name}")


# =========================
# SNIPPET 8: RENAME FILE
# =========================
old_file = documents_path / f"intro_copy_{student_id}.txt"
new_file = documents_path / f"intro_renamed_{student_id}.txt"

# If renamed file already exists, delete it first
if new_file.exists():
    new_file.unlink()

old_file.rename(new_file)

print(f"File renamed successfully from {old_file.name} to {new_file.name}.")


# =========================
# SNIPPET 9: DELETE FILE
# =========================
if new_file.exists():
    new_file.unlink()
    print(f"File deleted successfully from: {new_file}")
else:
    print(f"No file found to delete at: {new_file}")

# Create Directory

from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"

# Define base and new directory paths
documents_path = Path.home() / "Documents" / "Activity_5_Files"
new_dir = documents_path / f"data_{student_id}"

# Create the new directory
new_dir.mkdir(parents=True, exist_ok=True)

print(f"Subdirectory created at: {new_dir}")

# Write JSON File

import json
from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"
student_name = "Ronald Mickel Punongbayan"

# Define directory and file path
documents_path = Path.home() / "Documents" / "Activity_5_Files"
data_dir = documents_path / f"data_{student_id}"
data_dir.mkdir(parents=True, exist_ok=True)

# Sample data
data = {
    "name": student_name,
    "age": 18,
    "course": "Bachelor of Science in Mechanical Engineering"
}

# Write JSON file
file_path = data_dir / f"student_{student_id}.json"

with file_path.open("w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print(f"JSON file written at: {file_path}")

# Read JSON File

import json
from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"

# Define the path to the JSON file
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"data_{student_id}" / f"student_{student_id}.json"

# Read and display JSON content
with file_path.open("r", encoding="utf-8") as f:
    data = json.load(f)

print(data)

# Write CSV File

import csv
from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"
student_name = "Ronald Mickel Punongbayan"

# Define directory and file path
documents_path = Path.home() / "Documents" / "Activity_5_Files"
file_path = documents_path / f"students_{student_id}.csv"

# Sample data to write
rows = [
    ["Name", "Student ID", "Score"],
    ["Abo", "TUPM-25-143", 90],
    ["Lae", "TUPM-25-1432", 85],
    [student_name, student_id, 95]
]

# Write CSV file
with file_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(f"CSV file created at: {file_path}")

# Read CSV File

import csv
from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"

# Define the file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"students_{student_id}.csv"

# Read and display CSV content
with file_path.open("r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# File Not Found Handling

from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"

# Define a path to a file that does not exist
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"missing_file_{student_id}.txt"

# Attempt to read the file and handle error
try:
    print(file_path.read_text(encoding="utf-8"))
except FileNotFoundError:
    print(f"File not found for Student ID: {student_id}")

# Count .txt Files

from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"

# Define directory path
documents_path = Path.home() / "Documents" / "Activity_5_Files"

# Find all .txt files in the directory
txt_files = list(documents_path.glob("*.txt"))

# Display count and file names
print(f"Student ID: {student_id}")
print(f"Found {len(txt_files)} .txt files in {documents_path}")

for file in txt_files:
    print(file.name)

# File Metadata

import os
import time
from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"intro_{student_id}.txt"

# Retrieve and display file metadata
if file_path.exists():
    stat = file_path.stat()

    print(f"Student ID: {student_id}")
    print(f"File: {file_path.name}")
    print(f"Size: {stat.st_size} bytes")
    print(f"Last Modified: {time.ctime(stat.st_mtime)}")
else:
    print(f"File {file_path.name} not found for Student ID: {student_id}")

# Uppercase and Number Lines

from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

# Ensure file exists before reading
if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines))
    print(f"Sample file created for Student ID: {student_id}")

# Read, process, and rewrite file with numbered uppercase lines
lines = file_path.read_text().splitlines()

with file_path.open("w", encoding="utf-8") as f:
    for i, line in enumerate(lines, 1):
        f.write(f"{i}: {line.upper()}\n")

print(f"Lines formatted and updated in file: {file_path}")

# Reverse File Content

from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"

# Define file path
file_path = Path.home() / "Documents" / "Activity_5_Files" / f"lines_{student_id}.txt"

# Ensure file exists before processing
if not file_path.exists():
    sample_lines = ["Line 1", "Line 2", "Line 3"]
    file_path.write_text("\n".join(sample_lines))
    print(f"Sample file created for Student ID: {student_id}")

# Read, reverse, and overwrite the file
lines = file_path.read_text().splitlines()
lines.reverse()

with file_path.open("w", encoding="utf-8") as f:
    for line in lines:
        f.write(line + "\n")

print(f"File content reversed successfully: {file_path}")

# Merge Two Files

from pathlib import Path

# Personal details
student_id = "TUPM-25-0707"

# Define file paths
documents_path = Path.home() / "Documents" / "Activity_5_Files"

f1 = documents_path / f"intro_{student_id}.txt"
f2 = documents_path / f"lines_{student_id}.txt"
merged = documents_path / f"merged_{student_id}.txt"

# Ensure both source files exist
if not f1.exists():
    f1.write_text(f"Welcome {student_id} to File Handling in Python!")
    print(f"Sample intro file created for Student ID: {student_id}")

if not f2.exists():
    f2.write_text("Line 1\nLine 2\nLine 3")
    print(f"Sample lines file created for Student ID: {student_id}")

# Merge contents of both files
with merged.open("w", encoding="utf-8") as mf:
    mf.write(f1.read_text())
    mf.write("\n")
    mf.write(f2.read_text())

print(f"Files merged successfully for Student ID: {student_id}")