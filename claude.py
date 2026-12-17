"""Claude API ক্লায়েন্ট। Phase 1-এ স্ট্যাব।"""
import config


def generate(prompt: str) -> str:
    if not config.CLAUDE_API_KEY:
        return "[Claude] CLAUDE_API_KEY সেট করা নেই।"
    # TODO: Free quota যাচাই না করে বাস্তব কল যোগ করা হবে না।
    raise NotImplementedError("Claude API কল Phase 2-এর পর যোগ হবে।")
