"""ক্যাপশন ও Hashtag তৈরি।"""
from ai import prompts


def build_caption_prompt(topic: str) -> str:
    return prompts.CAPTION_PROMPT.format(topic=topic)
