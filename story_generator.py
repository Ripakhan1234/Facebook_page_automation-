"""গল্প তৈরি। AI দিয়ে, ব্যবহারকারীর নির্দেশনায়।"""
from ai import prompts


def build_story_prompt(topic: str, characters: list[str], duration: int = 60) -> str:
    return prompts.STORY_PROMPT.format(characters=", ".join(characters), topic=topic, duration=duration)
