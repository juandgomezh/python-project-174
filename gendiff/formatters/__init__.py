from gendiff.formatters.json import render as render_json
from gendiff.formatters.plain import render as render_plain
from gendiff.formatters.stylish import render_stylish

FORMATTERS = {
    "stylish": render_stylish,
    "plain": render_plain,
    "json": render_json,
}

def get_formatter(format_name):
    if format_name not in FORMATTERS:
        raise ValueError(f"Formato de salida no soportado: {format_name}")
    return FORMATTERS[format_name]