"""Gemini ক্লায়েন্ট। Phase 1-এ স্ট্যাব।"""
import config


def generate(prompt: str) -> str:
    if not config.GEMINI_API_KEY:
        return "[Gemini] GEMINI_API_KEY সেট করা নেই।"
    # TODO: Free quota যাচাই করে বাস্তব কল যোগ করা হবে।
    raise NotImplementedError("Gemini API কল পরবর্তী ধাপে যোগ হবে।")
