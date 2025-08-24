from __future__ import annotations
from pathlib import Path
from typing import Iterable, Iterator

def list_files(folder: Path, recursive: bool = True) -> Iterable[Path]:
    if recursive:
        yield from (p for p in folder.rglob("*") if p.is_file())
    else:
        yield from (p for p in folder.iterdir() if p.is_file())

def ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)

def next_available(path: Path) -> Path:
    if not path.exists():
        return path
    stem, suffix = path.stem, path.suffix
    i = 2
    while True:
        cand = path.with_name(f"{stem}_{i}{suffix}")
        if not cand.exists():
            return cand
        i += 1