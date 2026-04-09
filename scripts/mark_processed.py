#!/usr/bin/env python3
"""처리 완료된 영상 ID를 processed_videos.json에 기록합니다."""

import json
import sys
from pathlib import Path

PROCESSED_PATH = Path(__file__).resolve().parent.parent / "data" / "processed_videos.json"


def mark_processed(video_ids):
    if PROCESSED_PATH.exists():
        with open(PROCESSED_PATH, encoding="utf-8") as f:
            processed = json.load(f)
    else:
        processed = []

    for vid in video_ids:
        if vid not in processed:
            processed.append(vid)

    with open(PROCESSED_PATH, "w", encoding="utf-8") as f:
        json.dump(processed, f, ensure_ascii=False, indent=2)

    print(f"{len(video_ids)}개 영상 ID 기록 완료")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("사용법: python mark_processed.py <video_id> [video_id ...]", file=sys.stderr)
        sys.exit(1)
    mark_processed(sys.argv[1:])
