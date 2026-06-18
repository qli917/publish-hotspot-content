#!/usr/bin/env python3
"""Create a multi-platform publishing pack scaffold."""

from __future__ import annotations

import argparse
import re
from datetime import datetime
from pathlib import Path


PLATFORMS = {
    "sources.md": "# Sources\n\n- \n",
    "csdn.md": "# CSDN Draft\n\n## Title\n\n\n## Summary\n\n\n## Tags\n\n人工智能, AIGC, 大模型\n\n## Body\n\n",
    "xiaohongshu.md": "# Xiaohongshu Draft\n\n## Title Candidates\n\n1. \n2. \n3. \n\n## Cover Text\n\n\n## Body\n\n\n## Hashtags\n\n#人工智能 #AI #大模型\n\n## Image/Card Ideas\n\n- \n",
    "douyin.md": "# Douyin Draft\n\n## Cover Text\n\n\n## Hook\n\n\n## Script\n\n\n## Shot List\n\n- \n\n## Caption\n\n\n## Hashtags\n\n#人工智能 #AI #大模型\n",
    "wechat.md": "# WeChat Draft\n\n## Title Candidates\n\n1. \n2. \n3. \n\n## Digest\n\n\n## Body\n\n",
    "zhihu.md": "# Zhihu Draft\n\n## Question/Title\n\n\n## Direct Answer\n\n\n## Body\n\n",
    "toutiao.md": "# Toutiao Draft\n\n## Title Candidates\n\n1. \n2. \n3. \n\n## Lead\n\n\n## Body\n\n",
}

DATA_PACK = "# AI Data Pack\n\n[\n  {\n    \"title\": \"\",\n    \"summary\": \"\",\n    \"source_url\": \"\",\n    \"published_at\": \"\",\n    \"language\": \"zh-CN\",\n    \"metrics\": {},\n    \"confidence\": \"medium\",\n    \"notes\": \"\"\n  }\n]\n"

VIDEO_PLAN = """# Video Production Plan

## Platform

## Duration Target

## Input Sources

- data_pack.json

## Script

- 

## Captions

- 

## Assets

- video_assets/clips/
- video_assets/music/
- video_assets/images/
- video_assets/subtitles/

## FFmpeg Plan

```bash
# 1) concatenate clips
ffmpeg -f concat -safe 0 -i video_assets/clips/list.txt -c copy temp_main.mp4

# 2) overlay subtitle and cover/cut
ffmpeg -i temp_main.mp4 -vf "subtitles=video_assets/subtitles/srt.srt" -c:a copy temp_sub.mp4

# 3) final encode (vertical)
ffmpeg -i temp_sub.mp4 -vf "scale=1080:1920,setsar=1" -c:v libx264 -profile:v high -c:a aac -shortest output_final.mp4
```

## Validation

- resolution:
- duration:
- final_file:
"""


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text[:48] or "hotspot"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("topic", help="Topic name for the pack")
    parser.add_argument("--root", default=".", help="Directory where the pack is created")
    parser.add_argument("--date", default=datetime.now().strftime("%Y%m%d"))
    parser.add_argument("--with-video", action="store_true", help="Create video_plan.md and video_assets workspace")
    args = parser.parse_args()

    pack = Path(args.root) / f"publish_pack_{args.date}_{slugify(args.topic)}"
    pack.mkdir(parents=True, exist_ok=True)
    (pack / "data_pack.json").write_text(DATA_PACK, encoding="utf-8")

    for name, content in PLATFORMS.items():
        path = pack / name
        if not path.exists():
            path.write_text(content, encoding="utf-8")

    if args.with_video:
        video_plan_path = pack / "video_plan.md"
        if not video_plan_path.exists():
            video_plan_path.write_text(VIDEO_PLAN, encoding="utf-8")
        assets_root = pack / "video_assets"
        (assets_root / "clips").mkdir(parents=True, exist_ok=True)
        (assets_root / "music").mkdir(parents=True, exist_ok=True)
        (assets_root / "images").mkdir(parents=True, exist_ok=True)
        (assets_root / "subtitles").mkdir(parents=True, exist_ok=True)

    print(pack)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
