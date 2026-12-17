"""নির্ধারিত সময়ে কাজ শুরু। Cloudflare Cron থেকে GitHub Actions কল হয়।"""
from datetime import datetime
from zoneinfo import ZoneInfo

import config


def now_local() -> datetime:
    return datetime.now(ZoneInfo(config.TIMEZONE))
