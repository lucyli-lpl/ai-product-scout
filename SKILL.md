---
name: ai-product-scout
description: >-
  Discover and dissect high-taste, small-and-focused ("小而精") AI products, micro-tools,
  and creative projects from Show HN, Product Hunt, builder communities, and X (Twitter)
  posts for an AI Product Manager's portfolio. Zero-account, zero-ban-risk workflow using
  public web search, page fetching, and the FxTwitter API. Use when the user asks to scout
  AI product ideas, find weekend-buildable AI portfolio inspirations, look for cool AI
  projects to clone or remix, or dissect a specific X post as a product case study.
---

# AI Product Scout (小而精 AI 作品集选题雷达)

Help an AI Product Manager discover, filter, and dissect high-taste, small, completable AI products, prioritizing **high completion rate** (can be cloned/remixed in 1–7 days), **strong AI product taste**, and **AI that is actually necessary** to the product.

> Tool names below are neutral: "web search" = your agent's search tool (e.g. `search_web`, `WebSearch`); "page fetch" = your agent's URL-reading tool (e.g. `read_url`, `WebFetch`). Use whatever your runtime provides.

## Ground Rules (apply to every step)

1. **Facts come from fetched pages, not search snippets or memory.** Every claim in a card (what the product does, its tech, whether it is open-source, what the AI does) must be traceable to a page you actually fetched in this run. Anything you could not verify is either dropped or explicitly marked `（未核实）`. Never invent features, repos, or companion assets.
2. **One product per card.** Never merge two products into one pick ("A / B"). If two products illustrate the same idea, pick the better one and mention the other in one line at most.
3. **Show your scoring.** Every card exposes its criteria scores with one-line evidence (see Step 5), so the user can audit why it passed.

## Core Workflow

### Step 0: Load Scouting History (Dedupe)

Look for a scouting log (default: `scout-history.md` in the working directory, or a path the user has told you). It lists previously recommended projects (name + main URL + date).
- If found: exclude every project already in it, unless the user explicitly asks to revisit one.
- If not found: proceed, and note at the end that a log can be started.

### Step 1: Discover Candidates (Zero-Login, Zero-Ban-Risk)

Default time window: **the last 30 days** (the user may widen or narrow it). Put the current year and month in queries, and prefer results with a visible launch/post date inside the window.

Run targeted web searches across complementary sources. Avoid `site:x.com` (search engines rarely index it well); X demos are usually cross-posted to the sources below.

1. **Hacker News (Show HN)** — highest signal-to-noise:
   - `"Show HN" AI <current month> <current year>`
   - `"Show HN" AI canvas OR visual OR "micro tool" <current year>`
2. **Product Hunt** — strong visual polish and clear positioning:
   - `Product Hunt AI launch <current month> <current year> small tool`
3. **Indie / vibe-coding showcases** (r/SideProject, indie builder blogs, X-curated roundups):
   - `"weekend project" OR "tiny AI app" interactive demo <current year>`
   - `"design engineer" AI interactive UI github <current year>`

Vary at least one query per run (different niche, interaction keyword, or audience) so consecutive runs do not return the same pool.

> If the user provides specific `x.com` / `twitter.com` status URLs, skip broad discovery and go straight to Step 2. X is a first-class source only in this case; in broad discovery it is reached through cross-posts.

### Step 2: Enrich X Posts (When Exact Tweet URLs Exist)

For `x.com/<user>/status/<id>` or `twitter.com/<user>/status/<id>` URLs, run the bundled zero-login fetcher to get exact text, engagement metrics, quoted tweets, and embedded links:

```bash
python3 scripts/fetch_tweet.py <tweet_url_1> [tweet_url_2 ...]
```

The script calls the public `api.fxtwitter.com` endpoint (needs network access; if the sandbox blocks it, rely on search results or ask before bypassing the sandbox).

### Step 3: Verify Each Shortlisted Candidate (Mandatory)

For every candidate that might make the final list, **fetch its homepage / demo page** (and its Show HN / Product Hunt page or GitHub README if available). From the fetched content, write down:
- What it actually does (one sentence, in your own words, from the page)
- Launch / post date
- Where the AI runs at runtime (which step, what input → what output)
- Whether it needs persistent backend work (scheduled jobs, crawling, storage, auth, payments, real-time sync)

Drop any candidate whose real URL cannot be verified, or whose page contradicts what the search snippet implied.

### Step 4: Filter by AI Product Taste & Completion Rate

**Hard exclusions** (reject immediately):
- Big-lab model release news, benchmark debates, prompt-list clickbait, paid-course promotions, generic ChatGPT-wrapper chatbots.
- Massive platforms/SaaS suites needing months of engineering or complex multi-tenant infra.
- Projects already in the scouting history.
- Launched outside the time window (unless the user widened it).

**Veto gate — Why AI (must pass):**
State concretely what the AI does at runtime. Then ask: *if the AI were removed, would the product still basically work?* If yes (e.g. sliders that only change CSS variables, a gallery of static prompts, a template site), the AI is decoration → **reject**, regardless of how good the UI is.

**Then keep only projects passing at least 4 of these 6 criteria:**

1. **单点破局 (One Sharp Job)**: One concrete micro-pain point or one delightful experience. No feature bloat.
2. **去对话框化 (Beyond the Chatbox)**: AI is embedded into natural interaction (canvas, inline highlight, drag-and-drop, live preview, structured artifact) **and the AI itself drives that interaction** — a non-chat UI wrapped around non-AI logic does not count.
3. **10 秒 Aha Moment**: A visitor (or hiring manager) grasps the value within 10 seconds — ideally zero-login try-now or strong visual payoff.
4. **人机边界克制 (Human-in-the-Loop Taste)**: AI handles the tedious 80% while leaving clean, tactile human controls for the final 20%.
5. **高完成率 (Weekend–1 Week MVP)**: Core loop can be rebuilt with a lightweight stack (front end + 1–2 model calls). Apply the effort rules below before judging.
6. **可发散叙事 (Remixable for Portfolio)**: Easy to add a personal twist so the PM can tell a *Problem → Insight → Why AI → Interaction Design* story.

**Effort rules (for criterion 5 and the card's estimate):**
- Identify the **single hardest part** of the core loop and estimate it first; the total cannot be smaller than that.
- Add at least +2 days for each of: scheduled/background jobs, web crawling of arbitrary sites (JS rendering, anti-bot), persistent storage with user accounts, third-party OAuth, real-time multi-user sync.
- If the MVP is only feasible by faking/scripting the AI part, say so and estimate both "scripted demo" and "real AI" versions.

### Step 5: Output Curated "Portfolio Clone Cards"

**Source link rule:** every pick includes at least one real, directly clickable URL that you fetched in Step 3. Provide up to 3: **Original post / discussion** (X / Show HN / Product Hunt), **Live demo / website**, **GitHub repo**. Never write vague labels without a link, and never guess URLs.

Present **3 to 5** picks (quality over quantity; fewer is fine if few pass). Use this structure in Chinese:

```markdown
## 本期精选（共 N 个 · 时间窗：YYYY-MM-DD ~ YYYY-MM-DD）

### 1. <项目名> — <一句话核心价值>
- **直达链接**：[原帖/讨论](URL) · [在线 Demo / 官网](URL) · [GitHub](URL)（只保留本次实际打开核实过的链接；附发布日期与热度数据，如有）
- **它实际在做什么**：2 句话，只根据抓取到的页面写；未核实的细节标注（未核实）
- **Why AI（运行时 AI 在哪一步）**：输入什么 → AI 做什么 → 输出什么；去掉 AI 还剩什么
- **AI Product Taste 拆解**：
  - **交互巧思**：它如何避免做成普通聊天框？
  - **人机分工**：AI 做什么，人控制什么？
- **评分**：单点 ✓/✗ · 去对话框 ✓/✗ · 10 秒 Aha ✓/✗ · 人机边界 ✓/✗ · 高完成率 ✓/✗ · 可发散 ✓/✗（每项一句证据，可折叠成一行）
- **复刻可行性**：`难度：★☆☆ ~ ★★★` | `预计 MVP 周期：X 天` | `核心技术/API：...`
  - **最难的一块**：最可能卡住的环节，以及它为什么决定工期
- **PM 个人发散建议**：1~2 个具体微创新方向，避免纯抄袭，突出产品思考
```

End with a **1-line action prompt**: recommend the single best pick for this weekend (weigh completion odds *and* how much finishing it demonstrates AI product judgment), and ask whether the user wants to (a) deep-dive into a PRD + MVP spec for one pick, or (b) append this batch to the scouting log.

When appending to the log, add one line per pick: `- YYYY-MM-DD | <项目名> | <main URL> | picked/not picked`.
