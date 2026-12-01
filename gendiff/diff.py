from pathlib import Path

from gendiff.formatters.json import render as render_json
from gendiff.formatters.plain import render as render_plain
from gendiff.formatters.stylish import render_stylish
from gendiff.parser import get_format, parse

FORMATTERS = {"stylish": render_stylish, "plain": render_plain, "json": render_json}


def build_diff(data1: dict, data2: dict) -> list:
    nodes = []
    for key in sorted(data1.keys() | data2.keys()):
        if key not in data2:
            nodes.append({"key": key, "type": "deleted", "value": data1[key]})
        elif key not in data1:
            nodes.append({"key": key, "type": "added", "value": data2[key]})
        elif isinstance(data1[key], dict) and isinstance(data2[key], dict):
            nodes.append({
                "key": key,
                "type": "nested",
                "children": build_diff(data1[key], data2[key]),
            })
        elif data1[key] == data2[key]:
            nodes.append({"key": key, "type": "unchanged", "value": data1[key]})
        else:
            nodes.append({
                "key": key,
                "type": "changed",
                "old": data1[key],
                "new": data2[key],
            })
    return nodes


def read_file(path: str) -> str:
    return Path(path).resolve().read_text(encoding="utf-8")


def load_data(path: str) -> dict:
    file_format = get_format(path)
    return parse(read_file(path), file_format)


def generate_diff(file_path1, file_path2, format_name="stylish"):
    data1 = load_data(file_path1)
    data2 = load_data(file_path2)
    if format_name not in FORMATTERS:
        raise ValueError(f"Formato de salida no soportado: {format_name}")
    return FORMATTERS[format_name](build_diff(data1, data2))
