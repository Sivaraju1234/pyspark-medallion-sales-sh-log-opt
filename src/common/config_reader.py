import yaml
from pathlib import Path

def read_config(config_path: str) -> dict:
    """
    Reads a YAML config file and returns it as a dictionary.
    config_path is relative to the project root, e.g. 'configs/bronze.yaml'.

    File lives at: src/common/config_reader.py
    parents[0] = src/common/
    parents[1] = src/
    parents[2] = project_root/      <- correct anchor
    """
    project_root = Path(__file__).resolve().parents[2]
    resolved = project_root / config_path   # e.g. project_root/configs/bronze.yaml
    with open(resolved, "r") as f:
        config = yaml.safe_load(f)
    return config