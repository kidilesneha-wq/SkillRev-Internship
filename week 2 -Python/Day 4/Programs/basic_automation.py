# Basic File Backup Automation using shutil

from pathlib import Path
import shutil

SOURCE_FOLDER = Path(__file__).parent.parent / "Files"
BACKUP_FOLDER = SOURCE_FOLDER / "Backup"

BACKUP_FOLDER.mkdir(exist_ok=True)

for file_path in SOURCE_FOLDER.iterdir():
    if file_path.is_file() and file_path.suffix.lower() == ".txt":
        shutil.copy2(
            file_path,
            BACKUP_FOLDER / file_path.name
        )
        print(f"Backup created: {file_path.name}")

print("File backup automation completed!")