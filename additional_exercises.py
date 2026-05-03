from pathlib import Path

folder = Path.home() / "Documents" / "Activity_5_Files"
files = list(folder.glob("*.txt"))

results = []

for file in files:
    text = file.read_text(encoding="utf-8")

    lines = [line for line in text.splitlines() if line.strip()]
    words = text.split()
    chars = len(text)

    line_count = len(lines)
    word_count = len(words)

    words_per_line = word_count / line_count if line_count else 0
    chars_per_word = chars / word_count if word_count else 0

    results.append([
        file.name,
        line_count,
        word_count,
        chars,
        round(words_per_line, 2),
        round(chars_per_word, 2)
    ])

results.sort(key=lambda x: x[4], reverse=True)

print("\nFilename | Lines | Words | Characters | Words/Line | Chars/Word")
for r in results:
    print(r)

if results:
    print("\nMost dense file:", results[0][0])
    print("Least dense file:", results[-1][0])

from pathlib import Path
import string

folder = Path.home() / "Documents" / "Activity_5_Files"
files = list(folder.glob("*.txt"))

stopwords = {"the", "is", "and", "to", "a", "in", "of"}

word_freq = {}

for file in files:
    text = file.read_text().lower()

    for p in string.punctuation:
        text = text.replace(p, "")

    words = text.split()

    for word in words:
        if word not in stopwords:
            word_freq[word] = word_freq.get(word, 0) + 1

sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)

print("\nTop Word Frequencies:")
for word, count in sorted_words[:10]:
    print(word, ":", count)

from pathlib import Path
from datetime import datetime
import shutil

student_id = "TUPM-25-0707"
student_name = "Ronald Mickel Punongbayan"

source_folder = Path.home() / "Documents" / "Activity_5_Files"
backup_folder = Path.home() / "Documents" / "Activity_5_Exercises" / f"backup_{student_id}"
backup_folder.mkdir(parents=True, exist_ok=True)

file_to_backup = source_folder / f"intro_{student_id}.txt"

if file_to_backup.exists():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_file = backup_folder / f"{file_to_backup.stem}_{student_id}_{timestamp}.txt"
    shutil.copy(file_to_backup, backup_file)

    log_file = backup_folder / f"backup_log_{student_id}.txt"

    with log_file.open("a", encoding="utf-8") as log:
        log.write(f"""
Student: {student_name}
ID: {student_id}
Original File: {file_to_backup.name}
Backup File: {backup_file.name}
Timestamp: {timestamp}
Size: {backup_file.stat().st_size} bytes
Path: {backup_file}
--------------------------
""")

    print(f"Backup completed for {student_id} ({student_name})")
    print(f"File saved as: {backup_file.name}")
    print(f"Log updated at: {log_file}")
else:
    print("File not found for backup.")