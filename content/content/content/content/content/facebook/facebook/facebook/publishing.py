"""Facebook-এ প্রকাশ। DRY_RUN=true থাকলে বাস্তব প্রকাশ হবে না।"""
import config


def publish_post(message: str, media_path: str | None = None) -> dict:
    if config.DRY_RUN:
        return {"status": "dry_run", "message": message, "media": media_path}
    raise NotImplementedError("বাস্তব প্রকাশ ব্যবহারকারীর অনুমোদন ও Phase 8-এর পর।")
