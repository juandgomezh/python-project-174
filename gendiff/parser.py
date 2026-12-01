import json
from pathlib import Path

import yaml


def get_format(path):
    match Path(path).suffix:
        case ".json":
            return "json"
        case ".yml" | ".yaml":
            return "yaml"
        case _:
            raise ValueError(f"Formato no soportado: {path}")


def parse(content, file_format):
    match file_format:
        case "json":
            return json.loads(content)
        case "yaml":
            return yaml.safe_load(content)
        case _:
            raise ValueError(f"Formato no soportado: {file_format}")