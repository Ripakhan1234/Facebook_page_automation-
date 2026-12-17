"""Scene ক্রম ও দৈর্ঘ্য পরিচালনা।"""


def plan_scenes(scenes: list[str], seconds_per_scene: int = 10) -> list[dict]:
    return [{"index": i + 1, "text": s, "seconds": seconds_per_scene} for i, s in enumerate(scenes)]
