"""কনটেন্ট ইতিহাস (JSON ফাইল)। Phase 3-এ ব্যবহার বাড়বে।"""
import json
from pathlib import Path

PATH = Path(__file__).parent / "data" / "content_history.json"


def load() -> list:
    if not PATH.exists():
        return []
    return json.loads(PATH.read_text(encoding="utf-8"))


def append(record: dict) -> None:
    PATH.parent.mkdir(parents=True, exist_ok=True)
    items = load()
    items.append(record)
    PATH.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
