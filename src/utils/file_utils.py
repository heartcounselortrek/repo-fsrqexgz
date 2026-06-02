"""File system utility functions."""

import json
import os
from typing import Any, Dict, List, Optional


def read_text_file(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def write_text_file(filepath: str, content: str) -> None:
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def read_json_file(filepath: str) -> Any:
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json_file(filepath: str, data: Any, indent: int = 2) -> None:
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent)


def file_exists(filepath: str) -> bool:
    return os.path.isfile(filepath)


def get_file_size(filepath: str) -> int:
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return os.path.getsize(filepath)


def list_files(
    directory: str, extension: Optional[str] = None, recursive: bool = False
) -> List[str]:
    if not os.path.isdir(directory):
        raise NotADirectoryError(f"Not a directory: {directory}")
    files = []
    if recursive:
        for root, _, filenames in os.walk(directory):
            for filename in filenames:
                if extension is None or filename.endswith(extension):
                    files.append(os.path.join(root, filename))
    else:
        for entry in os.listdir(directory):
            full_path = os.path.join(directory, entry)
            if os.path.isfile(full_path):
                if extension is None or entry.endswith(extension):
                    files.append(full_path)
    return sorted(files)


def get_file_extension(filepath: str) -> str:
    _, ext = os.path.splitext(filepath)
    return ext


def ensure_directory(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def read_lines(filepath: str) -> List[str]:
    with open(filepath, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f.readlines()]


def count_lines(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as f:
        return sum(1 for _ in f)


def merge_json_files(filepaths: List[str]) -> Dict:
    merged: Dict = {}
    for fp in filepaths:
        data = read_json_file(fp)
        if isinstance(data, dict):
            merged.update(data)
    return merged
