import os
import shutil

# Folder to organize
folder = "sample_files"

# File categories
file_types = {
    "PDFs": [".pdf"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Text Files": [".txt"],
    "Documents": [".doc", ".docx"],
    "Spreadsheets": [".xls", ".xlsx"],
    "Presentations": [".ppt", ".pptx"],
    "Music": [".mp3", ".wav"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "ZIP Files": [".zip", ".rar"]
}

# Check if folder exists
if not os.path.exists(folder):
    print(f"Folder '{folder}' not found.")
    exit()

# Get all files
files = os.listdir(folder)

# Organize files
for file in files:

    source = os.path.join(folder, file)

    # Skip folders
    if os.path.isdir(source):
        continue

    filename, extension = os.path.splitext(file)

    extension = extension.lower()

    moved = False

    for category, extensions in file_types.items():

        if extension in extensions:

            destination_folder = os.path.join(folder, category)

            os.makedirs(destination_folder, exist_ok=True)

            destination = os.path.join(destination_folder, file)

            shutil.move(source, destination)

            print(f"Moved: {file} ➜ {category}")

            moved = True

            break

    if not moved:
        print(f"Skipped: {file} (Unknown file type)")

print("\nAll files organized successfully!")