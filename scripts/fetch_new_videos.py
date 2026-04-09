#!/usr/bin/env python3
"""YouTube RSS 피드에서 새 영상을 감지하고 키워드 필터링을 수행합니다."""

import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / "config" / "channels.json"
PROCESSED_PATH = BASE_DIR / "data" / "processed_videos.json"

ATOM_NS = "http://www.w3.org/2005/Atom"
YT_NS = "http://www.youtube.com/xml/schemas/2015"


def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


def load_processed():
    if not PROCESSED_PATH.exists():
        return []
    with open(PROCESSED_PATH, encoding="utf-8") as f:
        return json.load(f)


def fetch_rss(rss_url):
    """RSS 피드를 가져와 파싱합니다."""
    req = urllib.request.Request(rss_url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return ET.fromstring(resp.read())


def classify_category(title, keywords):
    """제목 기반으로 카테고리를 판별합니다."""
    title_lower = title.lower()
    if any(k in title_lower for k in ["시황", "브리핑", "마감", "마켓", "코스피", "코스닥", "증시"]):
        return "시황 브리핑"
    if any(k in title_lower for k in ["종목", "분석", "추천"]):
        return "종목 분석"
    if any(k in title_lower for k in ["경제", "뉴스", "요약", "전망"]):
        return "경제 뉴스 요약"
    return None


def matches_filter(title, keywords):
    """제목이 필터 키워드에 매칭되는지 확인합니다."""
    title_lower = title.lower()
    return any(k in title_lower for k in keywords)


def fetch_new_videos():
    config = load_config()
    processed = load_processed()
    keywords = config["filters"]["keywords"]
    new_videos = []

    for channel in config["channels"]:
        try:
            root = fetch_rss(channel["rss_url"])
        except Exception as e:
            print(f"[경고] {channel['name']} RSS 피드 실패: {e}", file=sys.stderr)
            continue

        for entry in root.findall(f"{{{ATOM_NS}}}entry"):
            video_id = entry.find(f"{{{YT_NS}}}videoId").text
            title = entry.find(f"{{{ATOM_NS}}}title").text
            published = entry.find(f"{{{ATOM_NS}}}published").text
            link = entry.find(f"{{{ATOM_NS}}}link").attrib["href"]

            if video_id in processed:
                continue

            if not matches_filter(title, keywords):
                continue

            category = classify_category(title, keywords)
            if category is None:
                category = "기타"

            new_videos.append({
                "video_id": video_id,
                "title": title,
                "channel": channel["name"],
                "url": link,
                "published": published,
                "category": category,
            })

    return new_videos


if __name__ == "__main__":
    videos = fetch_new_videos()
    print(json.dumps(videos, ensure_ascii=False, indent=2))
