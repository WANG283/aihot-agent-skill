---
name: aihot
description: 查询 AIHOT 中文 AI 资讯。用户问今天或最近 AI 圈发生了什么、AI 新闻/日报、大模型与 AI 产品发布、某家 AI 公司或话题的最新消息时使用。必须实时查询，不凭训练记忆回答新闻。
---

# AIHOT 查询

运行 `scripts/aihot.py` 获取最新条目：
- 今日早报：`python scripts/aihot.py today`
- 关键词：`python scripts/aihot.py search <关键词>`
- 排行榜：`python scripts/aihot.py ranking`

回答时给出条目标题、出处链接和时间；区分厂商自报与独立来源。
