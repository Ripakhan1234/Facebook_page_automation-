"""বাংলা উচ্চারণের নিয়ম ও বিশেষ শব্দের তালিকা।"""

PRONUNCIATION_RULES: dict[str, str] = {}


def apply_rules(text: str) -> str:
    for word, spoken in PRONUNCIATION_RULES.items():
        text = text.replace(word, spoken)
    return text
