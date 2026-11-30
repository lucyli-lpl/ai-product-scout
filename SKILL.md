---
name: ai-product-scout
description: >-
  Discover and dissect high-taste, small-and-focused ("小而精") AI products, micro-tools,
  and creative projects from X (Twitter), Show HN, and Product Hunt for an AI Product Manager's
  portfolio. Zero-account, zero-ban-risk workflow using public web search + FxTwitter API.
  Use when the user asks to scout AI product ideas, monitor X/Twitter for cool AI projects to
  clone or remix, find weekend-buildable AI portfolio inspirations, or dissect a specific X post
  as a product case study.
---

# AI Product Scout (小而精 AI 作品集选题雷达)

Help an AI Product Manager discover, filter, and dissect high-taste, small, completable AI products from X (Twitter) and builder communities (Show HN / Product Hunt), prioritizing **high completion rate** (can be cloned/remixed in 1–7 days) and **strong AI product taste**.

## Core Workflow

### Step 1: Discover Candidates (Zero-Login, Zero-Ban-Risk)

Run targeted `search_web` queries across 3 complementary high-signal sources (note: avoid `site:x.com` as search engines often block it; instead search X-curated showcases and builder communities where X demos are cross-posted):

1. **X Vibe-Coding & Indie Showcases**:
   - `PromptShipped OR "weekend project" AI interactive web app demo`
   - `"tiny AI app" OR "micro tool" OR "design engineer" AI interactive UI github`
2. **Hacker News (Show HN)** (high signal-to-noise, often cross-posted on X):
   - `"Show HN" AI visual OR canvas OR micro tool small app`
3. **Product Hunt / r/SideProject** (strong visual polish & clear positioning):
   - `"Product Hunt" OR "r/SideProject" minimal small AI web tool interactive`

> If the user provides specific `x.com` / `twitter.com` status URLs directly, skip broad discovery and go straight to Step 2.

### Step 2: Enrich X Posts (Optional, When Exact Tweet URLs Are Found)

When you have specific `x.com/<user>/status/<id>` or `twitter.com/<user>/status/<id>` URLs and want exact text, engagement metrics (likes/bookmarks/retweets), quoted tweets, or embedded links, run the bundled zero-login fetcher script:

```bash
python3 scripts/fetch_tweet.py <tweet_url_1> [tweet_url_2 ...]
```

Note: The script calls the public `api.fxtwitter.com` endpoint (requires network access; if sandbox blocks network, rely on `search_web` results or ask before bypassing sandbox).

### Step 3: Filter Strictly by AI Product Taste & Completion Rate

Reject noise aggressively. **Exclude**:
- Big-lab model release news, benchmark debates, prompt-list clickbait, paid-course promotions, or generic ChatGPT wrapper chatbots.
- Massive platforms/SaaS suites that require months of engineering, heavy backend infra, or complex multi-tenant auth to reproduce.

**Keep only projects that pass at least 4 of the 6 Taste & Completion Criteria**:

1. **单点破局 (One Sharp Job)**: Solves one concrete, relatable micro-pain point or delivers one delightful experience. No feature bloat.
2. **去对话框化 (Beyond the Chatbox)**: AI is embedded into natural interaction (drag-and-drop, canvas, spatial UI, inline highlight, sliders, live visual preview, structured artifact generation) rather than a plain chat window.
3. **10 秒 Aha Moment (Instant Visual/Utility Impact)**: A visitor (or hiring manager reviewing a portfolio) grasps the value within 10 seconds—ideally zero-login try-now or strong visual payoff.
4. **人机边界克制 (Human-in-the-Loop Taste)**: AI handles the tedious 80% (drafting, extraction, layout, synthesis) while leaving clean, tactile human controls for the final 20%.
5. **高完成率 (Weekend–1 Week MVP)**: Core loop can be cloned with a lightweight stack (e.g., Next.js / React + 1–2 LLM/multimodal API calls, no heavy infra), maximizing the odds of actually shipping a finished portfolio piece.
6. **可发散叙事 (Remixable for Portfolio)**: Easy to add a personal twist (different niche audience, sharper UX, localized workflow) so the PM can tell a compelling *Problem -> Insight -> Why AI -> Interaction Design* story.

### Step 4: Output Curated "Portfolio Clone Cards"

**Strict Source Link Rule (Mandatory)**:
- Every recommended project **MUST** include at least one **real, directly clickable URL** (never write vague labels like "from Show HN" without a link, and never invent or guess URLs).
- Prioritize providing up to 3 direct links per project whenever available: **Original Post / Discussion URL** (X post / Show HN thread / Product Hunt page), **Live Demo / Website URL**, and **GitHub Repo URL**.
- If a search summary only returns a redirect URL or lacks a direct link, run a targeted follow-up `search_web` query for the exact project name to verify its real homepage / GitHub / HN URL. Drop any candidate whose real URL cannot be verified.

Present **3 to 5** top picks (quality over quantity). Use this exact structure in Chinese:

```markdown
## 本期精选（共 N 个）

### 1. <项目名> — <一句话核心价值>
- **直达链接**：[原帖/讨论](URL) · [在线 Demo / 官网](URL) · [GitHub](URL)（保留实际核实到的链接，并附互动/热度数据如有）
- **解决什么问题 / 视觉亮点**：用 2 句话说清“为什么让人眼前一亮”
- **AI Product Taste 拆解**：
  - **交互巧思**：它如何避免做成普通聊天框？
  - **人机分工**：AI 做什么，人控制什么？
- **复刻可行性**：`难度：★☆☆ ~ ★★★` | `预计 MVP 周期：X 天` | `核心技术/API：...`
- **PM 个人发散建议（放进作品集的加分改法）**：给出 1~2 个具体微创新方向，避免纯抄袭，突出你的产品思考。
```

End with a **1-line action prompt**: recommend the single easiest-to-finish #1 pick for this weekend, and ask if the user wants to either (a) deep-dive into a PRD + MVP spec for one of them, or (b) save this brief to a local inspiration log.
