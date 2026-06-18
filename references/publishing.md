# Publishing Operations

## General Browser Checklist

1. Confirm the logged-in account if visible.
2. Open the platform's creation page.
3. Fill title/body/caption with the platform-specific draft.
4. Add tags, summary, cover text, and media when supported.
5. Save draft unless the user explicitly requested publishing.
6. For live publish, wait for success page or visible success state.
7. Record final URL, article ID, or draft status.

## CSDN Notes

- Markdown editor URL commonly starts with `https://editor.csdn.net/md`.
- The editor may use a Vue/Vuex state store. Prefer state updates or reliable clipboard insertion when normal fill collapses line breaks.
- Verify body line count or source markers before saving/publishing.
- Publishing settings usually require tags and may auto-add `人工智能` for AI topics.
- Summary limit is 256 Chinese characters.

## Douyin and Xiaohongshu Notes

- Do not assume text-only publishing works.
- If media is required, prepare scripts, captions, cover text, and asset prompts/shot list, then stop unless usable assets are available.
- If QR login, phone verification, CAPTCHA, or app confirmation appears, stop and ask the user to complete it.

## FFmpeg and Video Clips

- Keep production metadata (`video_plan.md`, `data_pack.json`, source URLs) in one folder.
- Use one standardized render target per platform (e.g., 1080x1920, H.264 + AAC).
- Verify output before publish:
  - 音画同步
  - 是否有断句空白
  - 封面比例是否符合平台
- Record final filename and command in local log.

## Chrome Publish Controls

- Use the logged-in Chrome context and follow explicit user intent for `save_draft` vs `publish`.
- Before clicking publish:
  - re-check title/body/captions
  - verify media list and tags are uploaded
  - check privacy/visibility settings
- Never report success without visible success state or stable draft URL.

## Safety

- Do not bypass platform anti-bot, CAPTCHA, login, or identity checks.
- Do not claim a post was published until a success page or stable published URL is visible.
- Keep a local copy of the final text before interacting with live pages.
