"""কেন্দ্রীয় কনফিগারেশন। কোনো Secret এখানে লেখা হবে না, শুধু পড়া হবে।"""
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def _get(name: str, default: str = "") -> str:
    return os.environ.get(name, default)


FB_PAGE_ID = _get("FB_PAGE_ID")
FB_PAGE_ACCESS_TOKEN = _get("FB_PAGE_ACCESS_TOKEN")
CLAUDE_API_KEY = _get("CLAUDE_API_KEY")
GEMINI_API_KEY = _get("GEMINI_API_KEY")

# DRY_RUN=true থাকলে কোনো বাস্তব Facebook প্রকাশ হবে না।
DRY_RUN = _get("DRY_RUN", "true").lower() == "true"

PAGE_NAME = "Facebook Page"  # পরে Page-এর আসল নাম দিন
TIMEZONE = "Asia/Dhaka"
