# AI 数据抓取规范

目标：在发布前输出可复核、可追溯的来源数据包（`data_pack.json`）。

1. 优先抓取渠道

- 官方模型文档与发布说明（OpenAI、Anthropic、Google、ModelScope 等官方站点）
- 平台公告与开发者博客
- 主要媒体的原始报道页面（保留正文抓取时间）
- 学术与预印本（arXiv、期刊、官方仓库 release）

2. 抓取字段

- `title`：标题
- `summary`：120~260 字
- `source_url`：原文链接
- `published_at`：带时区时间
- `language`：文本语言
- `metrics`：可选指标（heat、share、downloads 等）
- `confidence`：high / medium / low
- `notes`：不确定点与复核建议

3. 重复与质量控制

- 同一事件同一来源保留最新版本
- 同一事件不同来源按时间与可信度去重
- 对高敏感数字或主张至少两条来源交叉确认
- 不确定数据在草稿中标注“待核实”

4. 交付

- 结果存入 `data_pack.json`
- 对应文本中列出来源编号与对应条目
