"""
Path utilities for the scraper package.

This module provides common path manipulation utilities.
"""

import logging
import os
import re
from pathlib import Path
from typing import Dict, List, Optional, Union

logger = logging.getLogger(__name__)


def get_project_root(start_path: Optional[str] = None, levels_up: int = 2) -> str:
    """Get the project root directory by going up from a start path.

    Args:
        start_path: Starting path (defaults to current file location)
        levels_up: Number of directory levels to go up

    Returns:
        Absolute path to the project root
    """
    if start_path is None:
        # Get the directory of the current file
        start_path = os.path.abspath(__file__)

    path = Path(start_path)

    # Go up the specified number of levels
    for _ in range(levels_up):
        path = path.parent

    return str(path.absolute())


def ensure_data_directory(date_folder: str, subdir: str = "") -> str:
    """Ensure a data directory exists and return its path.

    Args:
        date_folder: The date folder name (e.g., "2025-06-01")
        subdir: Optional subdirectory within the date folder

    Returns:
        Absolute path to the directory

    Raises:
        ValueError: If the path contains directory traversal attempts
    """
    project_root = get_project_root()

    # Normalize and validate inputs to prevent path traversal
    date_folder = os.path.normpath(date_folder)
    if ".." in date_folder or date_folder.startswith("/") or date_folder.startswith("\\"):
        raise ValueError(f"Invalid date_folder: {date_folder}")

    if subdir:
        subdir = os.path.normpath(subdir)
        if ".." in subdir or subdir.startswith("/") or subdir.startswith("\\"):
            raise ValueError(f"Invalid subdir: {subdir}")
        data_path = os.path.join(str(find_date_dir(os.path.join(project_root, "data"), date_folder)), subdir)
    else:
        data_path = str(find_date_dir(os.path.join(project_root, "data"), date_folder))

    # Ensure the final path is within the project directory
    data_path = os.path.abspath(data_path)
    expected_prefix = os.path.abspath(os.path.join(project_root, "data"))
    if not data_path.startswith(expected_prefix):
        raise ValueError(f"Path traversal attempt detected: {data_path}")

    os.makedirs(data_path, exist_ok=True)
    return data_path


def ensure_directory(path: str) -> str:
    """Ensure a directory exists, creating it if necessary.

    Args:
        path: Directory path to ensure exists

    Returns:
        Absolute path to the directory
    """
    os.makedirs(path, exist_ok=True)
    return os.path.abspath(path)


def build_data_file_path(date_folder: str, filename: str, subdir: str = "") -> str:
    """Build a complete file path within the data directory structure.

    Args:
        date_folder: The date folder name (e.g., "2025-06-01")
        filename: The filename to create path for
        subdir: Optional subdirectory within the date folder

    Returns:
        Complete file path
    """
    directory = ensure_data_directory(date_folder, subdir)
    return os.path.join(directory, filename)


def get_data_directory_path(date_folder: str, subdir: str = "") -> str:
    """Get the path to a data directory without creating it.

    Args:
        date_folder: The date folder name (e.g., "2025-06-01")
        subdir: Optional subdirectory within the date folder

    Returns:
        Absolute path to the directory
    """
    project_root = get_project_root()

    if subdir:
        return os.path.join(project_root, "data", date_folder, subdir)
    else:
        return os.path.join(project_root, "data", date_folder)


# ---------------------------------------------------------------------------
# Date-folder layouts
#
# New data is always written flat:           data/YYYY-MM-DD/
# Archived data may be aggregated by month:  data/YYYY-MM/YYYY-MM-DD/
# ...or by year and month:                   data/YYYY/YYYY-MM/YYYY-MM-DD/
#
# Writers use the flat layout (date_dir_candidates()[0]); readers should use
# find_date_dir()/list_date_dirs() so archived dates stay discoverable.
# ---------------------------------------------------------------------------

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def date_dir_candidates(data_root: Union[str, Path], date_str: str) -> List[Path]:
    """All locations a date folder may live in, flat (canonical) layout first."""
    root = Path(data_root)
    year, month = date_str[:4], date_str[:7]
    return [root / date_str, root / month / date_str, root / year / month / date_str]


def _has_entries(directory: Path) -> bool:
    try:
        return any(directory.iterdir())
    except OSError:
        return False


def _pick_date_dir(date_str: str, existing: List[Path]) -> Path:
    """Choose among folders for the same date: prefer one with content, flat layout on ties."""
    if len(existing) == 1:
        return existing[0]
    populated = [d for d in existing if _has_entries(d)]
    chosen = (populated or existing)[0]
    logger.warning(f"Date {date_str} exists in multiple layouts ({', '.join(str(d) for d in existing)}); using {chosen}")
    return chosen


def find_date_dir(data_root: Union[str, Path], date_str: str) -> Path:
    """Return the existing folder for a date in any layout, else the flat path (for new data).

    Writers and readers both go through here, so a re-scrape of an archived date lands in the
    archive instead of creating a shadowing flat folder.
    """
    candidates = date_dir_candidates(data_root, date_str)
    existing = [c for c in candidates if c.is_dir()]
    if not existing:
        return candidates[0]
    return _pick_date_dir(date_str, existing)


def list_date_dirs(data_root: Union[str, Path]) -> Dict[str, Path]:
    """Map every YYYY-MM-DD folder found under data_root (any layout) to its path.

    If a date exists in several layouts, the populated one wins (flat on ties) and a warning is logged.
    """
    root = Path(data_root)
    found: Dict[str, List[Path]] = {}
    if not root.is_dir():
        return {}

    def scan(directory: Path) -> None:
        for item in sorted(directory.iterdir()):
            if item.is_dir() and _DATE_RE.match(item.name):
                found.setdefault(item.name, []).append(item)

    scan(root)  # flat
    for month_or_year in sorted(root.iterdir()):
        if not month_or_year.is_dir():
            continue
        if re.match(r"^\d{4}-\d{2}$", month_or_year.name):  # monthly archive
            scan(month_or_year)
        elif re.match(r"^\d{4}$", month_or_year.name):  # yearly archive
            for month in sorted(month_or_year.iterdir()):
                if month.is_dir() and re.match(r"^\d{4}-\d{2}$", month.name):
                    scan(month)
    return {date: _pick_date_dir(date, paths) for date, paths in found.items()}
