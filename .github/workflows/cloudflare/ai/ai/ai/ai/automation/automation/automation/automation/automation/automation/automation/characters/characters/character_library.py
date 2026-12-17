"""স্থায়ী চরিত্র লাইব্রেরি। প্রোফাইল JSON থেকে লোড হয়।"""
import json
from pathlib import Path

BASE = Path(__file__).parent


def load_characters() -> dict:
    with open(BASE / "character_profiles.json", encoding="utf-8") as f:
        return json.load(f)


def load_voices() -> dict:
    with open(BASE / "voice_profiles.json", encoding="utf-8") as f:
        return json.load(f)
