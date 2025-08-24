from dataclasses import dataclass
from pathlib import Path
from typing import Optional

@dataclass
class Options:
    """Example options for the starter engine.
    Replace/extend these fields as needed."""
    recursive: bool = True
    add_suffix: bool = True
    suffix_text: str = "_processed"

@dataclass
class Result:
    src: Path
    dest: Optional[Path]
    ok: bool
    reason: Optional[str] = None