# AI Product Scout (`ai-product-scout`)

An Agent Skill for **AI Product Managers** to discover, filter, and dissect high-taste, small-and-focused ("小而精") AI products from Show HN, Product Hunt, builder communities, and X (Twitter) posts — with **zero login and zero ban risk**. X posts are enriched directly when you supply their URLs; in broad discovery, X projects are found through their cross-posts.

专为 **AI 产品经理** 打造的开源 Agent Skill：无需登录 X 账号、0 封号风险，从 Show HN、Product Hunt、设计策展站、独立开发者社区和 X 帖子中挖掘并拆解“小而精、10 秒抓人、周末可复刻上线”的 AI 作品集灵感，并附带视觉审美校准：你先判断，再看外界评价，判断沉淀成你自己的品味档案。

---

## Why This Skill?

- **Zero Ban Risk**: Never touches your personal X cookies or account. Uses public search + the public `api.fxtwitter.com` endpoint for single-tweet enrichment.
- **Verified, Not Guessed**: Every pick is checked against its fetched homepage/demo; unverifiable details are dropped or marked. Recent-only by default (last 30 days) and deduped against a local scouting log.
- **Why-AI Veto**: A product is rejected if it would still basically work with the AI removed.
- **Select vs. Strengthen**: Cases are selected for how fast they hook a stranger; the PM's judgment shows in how they're strengthened. Selection criteria (scores shown on every card):
  1. **10-Second Aha (10 秒 Aha, required)** — the hook is visual, interaction, or a sharp niche utility; it must be explainable in one sentence + one GIF *and* backed by evidence
  2. **One Sharp Niche (单点够垂)**
  3. **Restrained Human–AI Split (人机分工克制)**
  4. **Room to Strengthen (可加强空间)**
  - Bonus: **Interface Fits the Task (界面贴合任务)** — chat where exploration needs it, direct manipulation where output is structured
- **Enhancement Menu**: every card proposes 1–2 concrete upgrades: design for failure, put the human–AI boundary right ([methodology](https://github.com/lucyli-lpl/ai-pm-fieldbook/tree/master/methodology)), sharper niche, or craft.
- **Portfolio Diversity**: hook types are logged; each run favors the type you have fewest of.
- **Visual Taste Calibration**: the AI never judges beauty alone. Visual claims need external curation signals (Godly, Land-book, Awwwards, Product Hunt rankings, X bookmark ratio) or a screenshot compared against your own `taste-profile.md`. Each run adds 3–5 curated visual pieces: you judge first, then reveal the outside view, and your verdicts build your taste profile.
- **Structured Output**: Every pick comes as a **Portfolio Clone Card** with hook type, Why-AI breakdown, auditable scores, an effort estimate anchored on the hardest part, and enhancement directions.

---

## Repository Structure

```text
ai-product-scout/
├── SKILL.md                 # Agent Skill instructions & taste criteria
├── scripts/
│   └── fetch_tweet.py       # Zero-login FxTwitter fetcher (Python stdlib only)
└── README.md
```

Created in your working directory on first use (not part of the repo):
- `scout-history.md` — recommended projects with hook type, for dedupe and diversity
- `taste-profile.md` — your own visual verdicts (likes / dislikes), the only reference for visual judgments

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
