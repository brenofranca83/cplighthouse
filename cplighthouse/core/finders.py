from functools import partial
from pathlib import Path
from typing import Callable, Generator, List


def get_files(
    folder: Path,
    patterns: List[str],
    exact_name: bool = False,
    forbidden_paths: List[str] = None,
) -> List[Path]:
    """
    recursively returns all files with the given patterns
    @param folder: a folder to search in
    @param patterns: a list of patterns to match
    @param exact_name: if true, the patterns are treated as exact file names,
    otherwise as suffixes
    @param forbidden_paths: a list of paths to ignore
    @return: a list of files
    """
    files = []
    for file in get_files_generator(folder, patterns, exact_name, forbidden_paths):
        files.append(file)
    return files


def get_files_generator(
    folder: Path,
    patterns: List[str],
    exact_name: bool = False,
    forbidden_paths: List[str] = None,
) -> Generator[Path, None, None]:
    """
    recursively yields files with the given patterns
    @param folder: a folder to search in
    @param patterns: a list of patterns to match
    @param exact_name: if true, the patterns are treated as exact file names,
    otherwise as suffixes
    @param forbidden_paths: a list of paths to ignore
    @return: a file generator
    """
    match = get_match_function(exact_name, patterns)
    for file in match_generator(folder, patterns, match, forbidden_paths):
        yield file


def match_generator(
    folder: Path,
    patterns: List[str],
    match: Callable,
    forbidden_paths: List[str] = None,
) -> Generator[Path, None, None]:
    if forbidden_paths is None:
        forbidden_paths = []
    for path in folder.iterdir():
        if is_valid_folder(path, forbidden_paths):
            yield from match_generator(path, patterns, match, forbidden_paths)
        elif match(path):
            yield path


def match_file_name(path, patterns):
    return path.is_file() and path.name in patterns


def match_file_suffix(path, patterns):
    return path.is_file() and strip_lower_case(path.suffix) in patterns


def get_match_function(exact_name, patterns):
    if exact_name:
        match = partial(match_file_name, patterns=patterns)
    else:
        escaped_patterns = [strip_lower_case(extension) for extension in patterns]
        match = partial(match_file_suffix, patterns=escaped_patterns)
    return match


def strip_lower_case(string: str) -> str:
    return string.strip(".").lower()


def is_valid_folder(path, forbidden_paths):
    return path.is_dir() and path.name not in forbidden_paths
