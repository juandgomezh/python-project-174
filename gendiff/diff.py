from pathlib import Path

from gendiff.formatters import get_formatter
from gendiff.parser import get_format, parse


def build_diff(first_file_data: dict, second_file_data: dict) -> list:
    nodes = []
    for key in sorted(first_file_data.keys() | second_file_data.keys()):
        if key not in second_file_data:
            nodes.append({"key": key, "type": "deleted", "value": first_file_data[key]})
        elif key not in first_file_data:
            nodes.append({"key": key, "type": "added", "value": second_file_data[key]})
        elif isinstance(first_file_data[key], dict) and isinstance(second_file_data[key], dict):
            nodes.append({
                "key": key,
                "type": "nested",
                "children": build_diff(first_file_data[key], second_file_data[key]),
            })
        elif first_file_data[key] == second_file_data[key]:
            nodes.append({"key": key, "type": "unchanged", "value": first_file_data[key]})
        else:
            nodes.append({
                "key": key,
                "type": "changed",
                "old": first_file_data[key],
                "new": second_file_data[key],
            })
    return nodes


def read_file(path: str) -> str:
    return Path(path).resolve().read_text(encoding="utf-8")


def load_data(path: str) -> dict:
    file_format = get_format(path)
    return parse(read_file(path), file_format)


def generate_diff(first_file_path, second_file_path, format_name="stylish"):
    first_file_data = load_data(first_file_path)
    second_file_data = load_data(second_file_path)
    formatter = get_formatter(format_name)
    return formatter(build_diff(first_file_data, second_file_data))
