"""Read-only discovery for existing libraries. Never extracts or renames files."""
import hashlib
import re
from pathlib import Path

VIDEO_EXTENSIONS = {'.mkv', '.mp4', '.avi', '.m4v', '.mov', '.ts', '.m2ts', '.mpg', '.mpeg', '.webm', '.wmv'}

def video_files(directory: Path) -> list[str]:
    root = directory.resolve()
    return sorted(str(p.resolve()) for p in directory.rglob('*')
                  if p.suffix.lower() in VIDEO_EXTENSIONS and p.is_file()
                  and not p.is_symlink() and p.resolve().is_relative_to(root)
                  and not any(part.startswith('.') for part in p.relative_to(directory).parts)
                  and not re.search(r'(^|[._ -])sample([._ -]|$)', p.stem, re.I))

def catalogue_suffix(directory: Path) -> str:
    return 'CATALOGUED-' + hashlib.sha256(str(directory.resolve()).encode()).hexdigest()[:16]

def episode_numbers(files: list[str], season: int) -> set[int]:
    result = set()
    for name in files:
        stem = Path(name).stem if Path(name).suffix.lower() in VIDEO_EXTENSIONS else Path(name).name
        # S01E01, S01E01E02 and 1x01 naming; avoid interpreting resolution/year as an episode.
        for match in re.finditer(r'(?i)(?<![a-z0-9])s(\d{1,3})(e\d{1,3}(?:[._+ -]?e\d{1,3})*)', stem):
            if int(match[1]) == season:
                result.update(int(n) for n in re.findall(r'e(\d+)', match[2], re.I))
        for match in re.finditer(r'(?i)(?<![a-z0-9])(\d{1,3})x(\d{1,3})(?!\d)', stem):
            if int(match[1]) == season:
                result.add(int(match[2]))
        for match in re.finditer(r'(?i)(?<![a-z0-9])s(\d{1,3})e(\d{1,3})-(?:e)?(\d{1,3})(?!\d)',stem):
            if int(match[1])==season and 0<=int(match[3])-int(match[2])<=100:
                result.update(range(int(match[2]),int(match[3])+1))
    return result


def catalogued_directories(root: Path, files: list[str]) -> set[Path]:
    """Top-level media directories already linked to database records, including partial seasons."""
    root = root.resolve()
    result = set()
    for file in files:
        try:
            parts = Path(file).resolve().relative_to(root).parts
        except (ValueError, OSError):
            continue
        if len(parts) > 1:
            result.add(root / parts[0])
    return result


def catalogued_roots(root: Path, records) -> set[Path]:
    """Recover explicitly catalogued roots, never guess a folder from a title.

    Source filenames can become stale after another importer replaces files.
    The catalogue suffix identifies the original directory independently of
    the filename's continued existence. Stay within the configured library.
    """
    root = root.resolve()
    result = set()
    for record in records:
        suffix = record.file_path_suffix
        if not suffix.startswith('CATALOGUED-'):
            continue
        for name in record.source_files or []:
            source = Path(name)
            if not source.is_absolute():
                continue
            source = source.resolve()
            if not source.is_relative_to(root):
                continue
            for parent in source.parents:
                if parent == root or not parent.is_relative_to(root):
                    break
                if catalogue_suffix(parent) == suffix:
                    if parent.is_dir():
                        result.add(parent)
                    break
    return result
