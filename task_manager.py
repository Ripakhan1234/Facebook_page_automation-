"""Command Handler। প্রতিটি Command একটি কাজের সঙ্গে যুক্ত।"""
import config
from storage import content_history

from automation import workflow


def run_command(command: str) -> str:
    if command == "STATUS":
        return f"Phase 1 স্ট্যাব চালু। DRY_RUN={config.DRY_RUN}। পূর্ববর্তী রেকর্ড: {len(content_history.load())}"
    if command == "PAGE REPORT":
        return str(workflow.run_performance_check())
    if command == "PUBLISH":
        return str(workflow.run_publishing())
    return f"'{command}' কমান্ড এখনো বাস্তবায়িত হয়নি।"
