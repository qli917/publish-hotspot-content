---
name: publish-hotspot-content
description: Research hot AI topics, collect source data, generate platform drafts, package short-form video clips with FFmpeg when needed, and publish or save drafts through Chrome workflows. Use when the user asks to抓热点/追热点/抓美国最火AI文章, scrape AI related data, rewrite into platform content, produce short-form video, and publish to CSDN/Xiaohongshu/Douyin/WeChat/Zhihu/Toutiao.
---

# Publish Hotspot Content

## Workflow

1. Confirm intent and scope: topic, target platforms, language/style, required outputs, and whether this is
   - text only, or
   - short video (Douyin/Xiaohongshu) with FFmpeg packaging.
2. Clarify data scope and freshness before generating narratives. Prefer official sources, primary channels, and tool/vendor docs for AI topics.
3. Crawl and normalize source material into a local data pack before writing publication content.
   - Deduplicate, keep publish dates, and keep source links and source snippets.
4. Create original Chinese content and platform adaptations, not direct translations.
5. If video is requested:
   - generate a shot script + captions + timing plan,
   - keep required voice/material list,
   - prepare FFmpeg command plan and resulting clip specs,
   - verify clip length and file format before publishing.
6. Adapt the same topic per platform instead of reposting one identical draft.
7. Prepare a local artifact bundle first, then perform live publishing only when explicitly requested.
8. Default to draft saving when ambiguous; confirm before any final public publish step.
9. After draft or publish actions, report platform, output path/title/status, and public/draft URL when available.

## Platform Routing

Read [references/platforms.md](references/platforms.md) before creating platform-specific content.

Use these defaults:

- `CSDN`: long Markdown technical analysis, title, summary, tags, references.
- `Xiaohongshu`: short note, high-hook title, readable paragraphs, emoji-light unless user prefers otherwise, topic tags, cover text, image ideas.
- `Douyin`: short video script, 15/30/60-second variants, hook, spoken lines, shot list, caption, hashtags, cover text.
- `WeChat`: deeper article, polished title, digest, section headings, cover title, source notes.
- `Zhihu`: answer or column style, stronger reasoning, objections, conclusion.
- `Toutiao/Baijiahao`: news commentary style, concise title variants, summary, source notes.

## Publishing Rules

- Treat publishing as a live side effect. Reconfirm only if the user's wording is ambiguous; otherwise follow explicit publish/save-draft wording.
- Never publish to Douyin or Xiaohongshu without required media assets unless the platform supports text-only and the user explicitly accepts that.
- For CSDN Markdown editor, prefer editor state APIs or reliable paste methods that preserve line breaks. Verify title, body length/lines, summary, tags, and final success page.
- If a platform blocks automation, login, CAPTCHA, asset upload, or manual confirmation, stop at a prepared draft and explain what remains.
- Keep source attribution compact. Long-form drafts should include links; short-form captions can omit links if the platform is hostile to outbound links, but local draft should retain source URLs.

## Local Artifacts

When producing multi-platform assets, create a directory like:

```text
publish_pack_YYYYMMDD_topic/
├── sources.md
├── data_pack.json
├── video_plan.md（需要视频时）
├── csdn.md
├── xiaohongshu.md
├── douyin.md
├── wechat.md
├── zhihu.md
└── toutiao.md
```

Use `scripts/prepare_platform_pack.py` to create the folder scaffold when helpful. Add `--with-video` to create video planning files and media directories.

## Data Collection Profile

For AI data capture, gather at least:

- title
- summary
- source URL
- publication time (timezone-aware)
- source language
- key metrics if available (followers/share/heat)
- confidence score (high / medium / low)
- notes on potential re-check points

Store these as structured JSON in `data_pack.json` for traceability.

## FFmpeg Packaging Pattern

- Keep source media in a local `video_assets/` folder (voice, music, clips, covers).
- Prefer deterministic output sizes: 1080x1920 for vertical, 1920x1080 for horizontal, 720x1280 if bandwidth constrained.
- Keep output codecs stable: H.264 (`libx264`) + AAC audio, baseline level compatible with major short-video platforms.
- Always test with a dry-run preview file before full render if available.
- Persist final clip path and ffmpeg command in `video_plan.md`.

## Quality Checklist

Before finalizing:

- Hot topic facts have dates and sources.
- Content is original and not a direct translation.
- Each platform version matches that platform's consumption style.
- CSDN/WeChat/Zhihu/Toutiao long-form drafts include source links.
- Xiaohongshu and Douyin include cover text and tags.
- Live publishing was only performed when explicitly requested.
