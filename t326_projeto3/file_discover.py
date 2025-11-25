from pathlib import Path
from typing import MutableSequence


def file_discover(
        path: Path,
        files: MutableSequence[Path],
        mandatory_extensions: tuple = ('.jpg', '.png', '.jpeg', '.PNG', '.JPG', '.JPEG')
) -> None:
    if path.is_dir():
        for child in path.iterdir():
            file_discover(child, files)

    if path.is_file() and path.suffix in mandatory_extensions:
        files.append(path)
