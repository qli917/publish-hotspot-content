# FFmpeg + Chrome 发布工作流

用途：从抓取素材到可发布短视频成片的最小闭环。

1. 素材整理

- 原始素材放入 `video_assets/clips/`
- BGM/音效放入 `video_assets/music/`
- 封面、表图放入 `video_assets/images/`
- 字幕（SRT）放入 `video_assets/subtitles/`

2. 先写 `video_plan.md`

- 输出时长目标（15/30/60 秒）
- 文案钩子与分镜
- 旁白与字幕文本
- ffmpeg 命令清单

3. 生成片段（常见顺序）

```bash
ffmpeg -f concat -safe 0 -i video_assets/clips/list.txt -c copy temp_main.mp4
ffmpeg -i temp_main.mp4 -vf "subtitles=video_assets/subtitles/srt.srt" -c:a copy temp_sub.mp4
ffmpeg -i temp_sub.mp4 -i video_assets/music/bgm.mp3 -c:v libx264 -preset medium -crf 22 -c:a aac -shortest output_final.mp4
```

4. 发布前检查

- 码率/分辨率符合平台：如竖屏 1080x1920
- 音频长度 >= 视频长度，避免播放提前结束
- 是否包含版权风险素材

5. Chrome 发布

- 使用用户浏览器会话手动完成登录与敏感确认
- 发布页提交前确认标题、正文、标签、封面和媒体上传完整
- 只在用户明确要求时执行“立即发布”，否则先保存草稿
