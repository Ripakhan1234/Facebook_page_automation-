"""মূল এন্ট্রি পয়েন্ট। Command অনুযায়ী কাজ চালায়।

ব্যবহার: python main.py STATUS
"""
import sys

from automation.task_manager import run_command

COMMANDS = ["PAGE REPORT", "IDEAS", "STORY", "SCRIPT", "CREATE VIDEO",
            "CREATE IMAGE", "CREATE POST", "PUBLISH", "STATUS"]


def main() -> int:
    command = " ".join(sys.argv[1:]).strip().upper() or "STATUS"
    if command not in COMMANDS:
        print(f"অজানা কমান্ড: {command}. সম্ভাব্য কমান্ড: {', '.join(COMMANDS)}")
        return 1
    result = run_command(command)
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
