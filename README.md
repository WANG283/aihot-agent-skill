# aihot-agent-skill

一个 **Agent Skill**：让支持 Skills 的 AI Agent（Qoder / Claude / Pi 等）实时查询
中文 AI 资讯站 AIHOT 的每日早报、热点事件和模型动态，而不是凭训练记忆回答新闻。

## 安装
把本仓库克隆到你的 Agent 的 skills 目录，例如：
```bash
git clone https://github.com/WANG283/aihot-agent-skill ~/.agents/skills/aihot
```

## 能力
- 查询今日/最近 AI 早报精选条目
- 按公司（OpenAI / Anthropic / Google / 小米 MiMo 等）或话题过滤
- 追踪模型排行榜变动

## 原理
Skill 通过 `scripts/aihot.py` 调用 AIHOT 的公开只读接口，匿名访问、无需 API Key，
并在 SKILL.md 里约束 Agent：新闻类问题必须实时查询，不许凭记忆编造。

## License
MIT
