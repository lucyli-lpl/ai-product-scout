# AI Product Scout (`ai-product-scout`)

An Agent Skill for **AI Product Managers** to discover, filter, and dissect high-taste, small-and-focused ("小而精") AI products from X (Twitter), Show HN, and Product Hunt — with **zero login and zero ban risk**.

专为 **AI 产品经理** 打造的开源 Agent Skill：无需登录 X 账号、0 封号风险，从 X 热门项目聚合源、Show HN、Product Hunt 挖掘并拆解“小而精、高审美、周末可复刻上线”的 AI 作品集灵感。

---

## Why This Skill?

- **Zero Ban Risk**: Never touches your personal X cookies or account. Uses public search + the public `api.fxtwitter.com` endpoint for single-tweet enrichment.
- **Built-in AI Product Taste Filter**: Rejects generic chatbot wrappers, benchmark noise, and bloated platforms. Prioritizes 6 criteria:
  1. **One Sharp Job (单点破局)**
  2. **Beyond the Chatbox (去对话框化)**
  3. **10-Second Aha Moment (10 秒视觉/价值冲击)**
  4. **Human-in-the-Loop Restraint (人机边界克制)**
  5. **High Completion Rate (1–7 天可落地 MVP)**
  6. **Remixable PM Narrative (可加入个人视角发散)**
- **Structured Output**: Every pick comes as a **Portfolio Clone Card** with interaction breakdown, effort estimate, and remix angles.

---

## Repository Structure

```text
ai-product-scout/
├── SKILL.md                 # Agent Skill instructions & taste criteria
├── scripts/
│   └── fetch_tweet.py       # Zero-login FxTwitter fetcher (Python stdlib only)
└── README.md
```

---

## Quick Start

### Install as an Agent Skill

Copy this folder into your agent's global or workspace skills directory:

```bash
# Antigravity (Global)
cp -r ai-product-scout ~/.gemini/config/skills/ai-product-scout

# Claude Code (Project)
cp -r ai-product-scout .claude/skills/ai-product-scout
```

### Fetch a Specific X Post (No Login Required)

```bash
python3 scripts/fetch_tweet.py https://x.com/<user>/status/<tweet_id>
```

---

## License

MIT
