from dataclasses import dataclass
from pathlib import Path
import datetime

@dataclass
class FileInfo:
    path: Path
    size: int
    modified: datetime.datetime
    extension: str