from pathlib import Path
from .file_info import FileInfo
import os
import datetime

class FileIndexer:
    def __init__(self, base_path: str):
        self.base_path = Path(base_path)
        self.index = []   # <--- store FileInfo objects here

    def scan(self):
        if not self.base_path.exists():
            raise FileNotFoundError(f"{self.base_path} does not exist")

        for root, dirs, files in os.walk(self.base_path):
            for f in files:
                full = Path(root) / f
                info = FileInfo(
                    path=full,
                    size=full.stat().st_size,
                    modified=datetime.datetime.fromtimestamp(full.stat().st_mtime),
                    extension=full.suffix
                )
                self.index.append(info)

    def filter_by_extension(self, ext: str):
        return [f for f in self.index if f.extension == ext]

    def sort_by_size(self, reverse=False):
        return sorted(self.index, key=lambda f: f.size, reverse=reverse)