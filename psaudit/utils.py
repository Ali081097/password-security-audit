from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # proje kökü

def _read_lines(relative_path: str):
    path = ROOT / relative_path
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def load_passwords(relative_path: str):
    return _read_lines(relative_path)

def load_common_words(relative_path: str):
    return set(w.lower() for w in _read_lines(relative_path))