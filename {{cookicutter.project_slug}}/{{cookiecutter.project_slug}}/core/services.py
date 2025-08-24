from __future__ import annotations
import shutil
from pathlib import Path
from typing import Iterator, Iterable, Callable
from .models import Options, Result
from .io_utils import list_files, ensure_dir, next_available

ProgressCb = Callable[[int, int], None]
LobCb = Callable[[str], None]

class ProcessService:
    """Starter engine: copies files to an output folder and (optionally) appends a suffix.
    Replace the inner logic with your actual business rules (rename/sort/resize/etc.)."""

    def preview(self, inputs: Iterable[Path], out_dir: Path, opts: Options) -> list[Result]:
        out: list[Result] = []
        for p in inputs:
            dst_name = (p.stem + opts.suffix_text + p.suffix) if opts.add_suffix else p.name
            out.append(Result(src=p, dst=out_dir / dst_name, ok=True))
        return out

    def execute(
        self,
        inputs: Iterable[Path],
        out_dir: Path,
        opts: Options,
        progress: ProgressCb | None = None,
        log: LobCb | None = None
    ) -> Iterator[Result]:
        files = list(inputs)
        total = len(files)
        ensure_dir(out_dir)
        for i, p in enumerate(files, 1):
            try:
                dst_name = (p.stem + opts.suffix_text + p.suffix) if opts.add_suffix else p.name
                dst = next_available(out_dir / dst_name)
                ensure_dir(dst.parent)
                shutil.copy2(p, dst)
                yield Result(p, dst, True)
            except Exception as e:
                if log: log(f"[ERROR] {p.name}: {e}")
                yield Result(p, None, False, str(e))
            finally:
                if progress: progress(i, total)

