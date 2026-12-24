# File Organizer using os and shutil

from pathlib import Path
import shutil

SOURCE_FOLDER = Path(__file__).parent.parent / "Files" / "To_Organize"

if not SOURCE_FOLDER.exists():
    SOURCE_FOLDER.mkdir(parents=True)

for file_path in SOURCE_FOLDER.iterdir():
    if file_path.is_file():
        extension = file_path.suffix[1:].lower() or "no_extension"

        destination_folder = SOURCE_FOLDER / extension
        destination_folder.mkdir(exist_ok=True)

        shutil.move(
            str(file_path),
            str(destination_folder / file_path.name)
        )

print("Files organized successfully!")