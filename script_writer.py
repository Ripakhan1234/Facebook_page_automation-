"""ব্যবহারকারীর স্ক্রিপ্ট বিশ্লেষণ ও Scene ভাগ। Phase 6-এ যোগ হবে।"""


def split_into_scenes(script: str) -> list[str]:
    return [s.strip() for s in script.split("\n\n") if s.strip()]
