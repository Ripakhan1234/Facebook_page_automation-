# System Architecture

Cloudflare Cron/Worker -> GitHub Actions (workflow_dispatch) -> main.py -> Command Handler (automation/task_manager.py) -> মডিউল (ai, facebook, content, characters, image, video, voice, storage)

- Claude: প্রধান পরিকল্পনা ও কোড
- Gemini: সহযোগী AI
- Python: মূল যুক্তি
- FFmpeg: ভিডিও একত্র করা
- GitHub: কোড, ইতিহাস, Actions
