"""Facebook Insights সংগ্রহ। Phase 2-এ Read-only Test হবে।"""
import config


def fetch_page_insights() -> dict:
    if not config.FB_PAGE_ACCESS_TOKEN:
        return {"status": "skipped", "reason": "FB_PAGE_ACCESS_TOKEN নেই"}
    raise NotImplementedError("Insights কল Phase 2-এ যোগ হবে।")
