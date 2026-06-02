"""Comprehensive tests for file_utils module."""

import json
import os
import tempfile

import pytest

from src.utils.file_utils import (
    count_lines,
    ensure_directory,
    file_exists,
    get_file_extension,
    get_file_size,
    list_files,
    merge_json_files,
    read_json_file,
    read_lines,
    read_text_file,
    write_json_file,
    write_text_file,
)


@pytest.fixture
def tmp_dir():
    with tempfile.TemporaryDirectory() as d:
        yield d


class TestReadWriteTextFile:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        write_text_file(path, "hello world")
        assert read_text_file(path) == "hello world"

    def test_write_creates_directories(self, tmp_dir):
        path = os.path.join(tmp_dir, "sub", "dir", "file.txt")
        write_text_file(path, "nested")
        assert read_text_file(path) == "nested"

    def test_read_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError):
            read_text_file("/nonexistent/file.txt")

    def test_overwrite(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        write_text_file(path, "first")
        write_text_file(path, "second")
        assert read_text_file(path) == "second"


class TestReadWriteJsonFile:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.json")
        data = {"key": "value", "num": 42}
        write_json_file(path, data)
        assert read_json_file(path) == data

    def test_write_list(self, tmp_dir):
        path = os.path.join(tmp_dir, "list.json")
        data = [1, 2, 3]
        write_json_file(path, data)
        assert read_json_file(path) == data

    def test_write_creates_directories(self, tmp_dir):
        path = os.path.join(tmp_dir, "nested", "data.json")
        write_json_file(path, {"a": 1})
        assert read_json_file(path) == {"a": 1}

    def test_custom_indent(self, tmp_dir):
        path = os.path.join(tmp_dir, "indented.json")
        write_json_file(path, {"a": 1}, indent=4)
        content = read_text_file(path)
        assert "    " in content


class TestFileExists:
    def test_existing_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "exists.txt")
        write_text_file(path, "content")
        assert file_exists(path) is True

    def test_nonexistent_file(self):
        assert file_exists("/nonexistent/file.txt") is False

    def test_directory_returns_false(self, tmp_dir):
        assert file_exists(tmp_dir) is False


class TestGetFileSize:
    def test_size(self, tmp_dir):
        path = os.path.join(tmp_dir, "sized.txt")
        write_text_file(path, "12345")
        assert get_file_size(path) == 5

    def test_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError, match="File not found"):
            get_file_size("/nonexistent/file.txt")


class TestListFiles:
    def test_list_all(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            write_text_file(os.path.join(tmp_dir, name), "")
        files = list_files(tmp_dir)
        assert len(files) == 3

    def test_filter_by_extension(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            write_text_file(os.path.join(tmp_dir, name), "")
        files = list_files(tmp_dir, extension=".txt")
        assert len(files) == 2
        assert all(f.endswith(".txt") for f in files)

    def test_recursive(self, tmp_dir):
        write_text_file(os.path.join(tmp_dir, "top.txt"), "")
        sub = os.path.join(tmp_dir, "sub")
        os.makedirs(sub)
        write_text_file(os.path.join(sub, "nested.txt"), "")
        files = list_files(tmp_dir, recursive=True)
        assert len(files) == 2

    def test_recursive_with_extension(self, tmp_dir):
        write_text_file(os.path.join(tmp_dir, "a.txt"), "")
        write_text_file(os.path.join(tmp_dir, "b.py"), "")
        sub = os.path.join(tmp_dir, "sub")
        os.makedirs(sub)
        write_text_file(os.path.join(sub, "c.txt"), "")
        files = list_files(tmp_dir, extension=".txt", recursive=True)
        assert len(files) == 2

    def test_non_recursive_skips_subdirs(self, tmp_dir):
        write_text_file(os.path.join(tmp_dir, "top.txt"), "")
        sub = os.path.join(tmp_dir, "subdir")
        os.makedirs(sub)
        write_text_file(os.path.join(sub, "nested.txt"), "")
        files = list_files(tmp_dir)
        assert len(files) == 1
        assert files[0].endswith("top.txt")

    def test_not_a_directory_raises(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        write_text_file(path, "")
        with pytest.raises(NotADirectoryError):
            list_files(path)


class TestGetFileExtension:
    def test_txt(self):
        assert get_file_extension("file.txt") == ".txt"

    def test_py(self):
        assert get_file_extension("/path/to/script.py") == ".py"

    def test_no_extension(self):
        assert get_file_extension("Makefile") == ""

    def test_double_extension(self):
        assert get_file_extension("archive.tar.gz") == ".gz"


class TestEnsureDirectory:
    def test_create_new(self, tmp_dir):
        path = os.path.join(tmp_dir, "new", "dir")
        ensure_directory(path)
        assert os.path.isdir(path)

    def test_existing_directory(self, tmp_dir):
        ensure_directory(tmp_dir)
        assert os.path.isdir(tmp_dir)


class TestReadLines:
    def test_basic(self, tmp_dir):
        path = os.path.join(tmp_dir, "lines.txt")
        write_text_file(path, "line1\nline2\nline3\n")
        lines = read_lines(path)
        assert lines == ["line1", "line2", "line3"]

    def test_empty_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "empty.txt")
        write_text_file(path, "")
        lines = read_lines(path)
        assert lines == []


class TestCountLines:
    def test_count(self, tmp_dir):
        path = os.path.join(tmp_dir, "count.txt")
        write_text_file(path, "one\ntwo\nthree\n")
        assert count_lines(path) == 3

    def test_single_line(self, tmp_dir):
        path = os.path.join(tmp_dir, "single.txt")
        write_text_file(path, "only one")
        assert count_lines(path) == 1


class TestMergeJsonFiles:
    def test_merge_two(self, tmp_dir):
        p1 = os.path.join(tmp_dir, "a.json")
        p2 = os.path.join(tmp_dir, "b.json")
        write_json_file(p1, {"a": 1})
        write_json_file(p2, {"b": 2})
        merged = merge_json_files([p1, p2])
        assert merged == {"a": 1, "b": 2}

    def test_overlapping_keys(self, tmp_dir):
        p1 = os.path.join(tmp_dir, "a.json")
        p2 = os.path.join(tmp_dir, "b.json")
        write_json_file(p1, {"key": "first"})
        write_json_file(p2, {"key": "second"})
        merged = merge_json_files([p1, p2])
        assert merged["key"] == "second"

    def test_skip_non_dict(self, tmp_dir):
        p1 = os.path.join(tmp_dir, "dict.json")
        p2 = os.path.join(tmp_dir, "list.json")
        write_json_file(p1, {"a": 1})
        write_json_file(p2, [1, 2, 3])
        merged = merge_json_files([p1, p2])
        assert merged == {"a": 1}
