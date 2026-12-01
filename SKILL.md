---
name: ai-product-scout
description: >-
  Discover and dissect high-taste, small-and-focused ("小而精") AI products, micro-tools,
  and creative projects from Show HN, Product Hunt, design galleries, builder communities,
  and X (Twitter) posts for an AI Product Manager's portfolio, and run a visual-taste
  calibration loop alongside. Zero-account, zero-ban-risk workflow using public web search,
  page fetching, and the FxTwitter API. Use when the user asks to scout AI product ideas,
  find weekend-buildable AI portfolio inspirations, look for cool AI projects to clone or
  remix, calibrate their visual taste, or dissect a specific X post as a product case study.
---

# AI Product Scout (小而精 AI 作品集选题雷达)

Help an AI Product Manager find small, completable AI products that **grab attention within 10 seconds**, rebuild them, and **strengthen them with their own AI product judgment** — producing a portfolio of varied, finished pieces for resumes and social media. Alongside, run a **visual calibration loop** so the user's visual taste improves and gets recorded over time.

Two stages, two different standards:
- **Selecting a case** asks: does it hook a stranger fast, is the AI necessary, can it be finished?
- **Strengthening a case** is where the PM's judgment shows (error handling, human–AI boundary, sharper niche, craft). Do not demand that judgment from the original; most small tools don't have it, and that gap is the opportunity.

> Tool names below are neutral: "web search" = your agent's search tool (e.g. `search_web`, `WebSearch`, `search_web_pages`); "page fetch" = your agent's URL-reading tool (e.g. `fetch_page_content`, `web_fetch`, `WebFetch`, `read_url`); "screenshot" = any browser tool/subagent that can render a page and let you look at it. Use whatever your runtime provides.

## Ground Rules (apply to every step)

1. **Facts come from fetched pages, not search snippets or memory.** Every claim in a card must be traceable to a page you fetched in this run. Anything unverified is dropped or marked `（未核实）`. Never invent features, repos, or companion assets.
2. **One product per card.** Never merge two products into one pick.
3. **Show your scoring with evidence** (see Step 6), so the user can audit every pass.
4. **Never judge visual beauty on your own.** Visual quality counts only with external curation evidence or a screenshot compared against the user's taste references (see Step 4). Otherwise mark it `视觉待你判断`.

## Files the Skill Reads and Writes

Prefer storing both in a single dedicated personal folder (e.g. the user's portfolio directory or skill data folder) rather than scattering them across unrelated work workspaces. If no path has been configured yet, ask where to save them before creating them for the first time.

- **`scout-history.md`** — every recommended project, one line each:
  `- YYYY-MM-DD | <项目名> | <main URL> | hook: 视觉/交互/功能 | picked/not picked`
- **`taste-profile.md`** — the user's visual taste, built from their own verdicts:
  ```markdown
  ## 喜欢
  - <名称> | <URL> | 我的判断：<一句话，用户原话> | 外部信号：<Godly / SOTD / …>
  ## 不喜欢 / 看着高级但平庸
  - <名称> | <URL> | 我的判断：<一句话> | 外部信号：<…>
  ```
  Only the user's own words go in "我的判断". Never fill it in for them.

If either file is missing, proceed and offer to start it at the end.

## Core Workflow

### Step 0: Load History and Taste Profile

- Exclude every project already in `scout-history.md` unless the user asks to revisit one.
- Count hook types among the user's **picked** projects. The type with the fewest picks gets priority this run (portfolio diversity).
- Read `taste-profile.md` if present; it is the only reference for visual judgments.

### Step 1: Discover Candidates (Zero-Login, Zero-Ban-Risk)

Default time window: **the last 30 days** (the user may change it). Put the current year and month in queries, prefer results with a visible date inside the window, and vary at least one query per run.

Run **both Track A and Track B by default**; if the user explicitly asks for only project ideas or only visual calibration, run just that track to keep the session fast and focused.

**Track A — AI product cases** (for clone cards):
1. **X (Twitter) direct search** (when your runtime has an agent search tool that indexes `x.com`, such as Keenable `site: "x.com"` or Parallel `site:x.com`): search e.g. `site:x.com ("built a" OR "shipped" OR "weekend project" OR "side project") AI tool OR app <year>`, then run Step 2 (`fetch_tweet.py` / FxTwitter) to verify full text and calculate **bookmarks ÷ likes**. If your search tool blocks `site:x.com`, fall back to X cross-posts via the sources below.
2. **Show HN**: `"Show HN" AI <month> <year>`, `"Show HN" AI tool <niche keyword> <year>`
3. **Product Hunt**: `Product Hunt AI launch <month> <year>` — note Product of the Day / top-5 placements
4. **Indie showcases** (r/SideProject, builder blogs, X roundups): `"weekend project" OR "tiny AI app" demo <year>`, `"design engineer" AI interactive <year>`

**Track B — Visual calibration** (curated visual work, AI not required):
- Design galleries: **Godly** (godly.website), **Land-book**, **Awwwards** (Site of the Day / Honorable Mention), **Siteinspire**, **Minimal Gallery**, **One Page Love**
- Search e.g. `Awwwards site of the day <month> <year>`, `godly website <category>`, `land-book <category> <year>`
- Prefer categories close to the user's portfolio: tools, AI products, personal sites, data/reading interfaces

If the user provides `x.com` / `twitter.com` status URLs directly, go straight to Step 2.

### Step 2: Enrich X Posts (When Exact Tweet URLs Exist)

```bash
python3 scripts/fetch_tweet.py <tweet_url_1> [tweet_url_2 ...]
```

Calls the public `api.fxtwitter.com` endpoint (needs network; if blocked, rely on search results or ask before bypassing the sandbox). Record **bookmarks ÷ likes**: a high ratio (roughly ≥ 0.3) means people want to save it, a useful external signal for visual and utility hooks.

### Step 3: Verify Each Shortlisted Candidate (Mandatory)

Fetch each candidate's homepage / demo (and its Show HN / PH page or README if available). From fetched content, note:
- What it actually does (one sentence, your own words)
- Launch / post date
- Where the AI runs at runtime (input → AI step → output)
- Whether it needs persistent backend work (scheduled jobs, crawling, storage, auth, payments, real-time sync)
- External signals found (gallery listing, PH ranking, bookmark ratio, notable reposts)

Drop candidates whose URL cannot be verified or whose page contradicts the snippet.

### Step 4: Judge the Visual Hook (Evidence Only)

A visual judgment is allowed only with at least one of:
1. **External curation signal**: listed on a design gallery above, PH Product of the Day / top 5, high X bookmark ratio, or reposted by recognized designers.
2. **Screenshot + taste reference**: you rendered and looked at the page, and compared it with `taste-profile.md` — ask "is this closer to what the user likes or dislikes, and why?", not "is this beautiful in general?". Watch for your own bias toward generic polish (glossy gradients, dark-plus-gold "luxury", default card grids); distinctiveness beats slickness.

With neither, write `视觉待你判断` and give the link.

### Step 5: Filter Track A Cases

**Hard exclusions**: big-lab release news, benchmark debates, prompt-list clickbait, paid courses, generic ChatGPT-wrapper chatbots; zero-traction hackathon/challenge throwaways built purely to fit a prompt rather than a real user need; massive platforms needing months of engineering; projects in history; launched outside the time window.

**Veto gates (all 3 must pass):**
1. **Why AI**: state what the AI does at runtime. If the product would still basically work with the AI removed (sliders that only change CSS, a static prompt gallery, a template site), reject it.
2. **Not Just a General-Assistant Call**: ask *could a user get 80% of the same result by simply opening a general multimodal assistant (e.g. ChatGPT / Doubao) and sending a photo or one prompt?* If yes, reject it — a standalone micro-tool must earn its existence via dedicated structured UI, workflow embedding, batch/persistent state, or dramatically lower friction.
3. **Real User Behavior (Not Demo Fantasy)**: ask *would the target audience actually open a new standalone tool in this real-world moment and complete the loop?* Reject wishful-thinking demos with mismatched user habits (e.g. expecting low-vision seniors to adopt a new web app, or expecting messy-room owners to tidy up just from seeing an AI-rendered photo).

**Selection criteria** (keep projects that pass 10-Second Aha plus at least 2 of the other 3):

1. **10 秒 Aha (required)** — a stranger scrolling a resume or feed thinks "that's good" within 10 seconds. The hook is one of:
   - **视觉 (Visual)**: striking enough to screenshot — must be backed by Step 4 evidence
   - **交互 (Interaction)**: a way of operating that feels clever
   - **功能 (Utility)**: niche enough to hit one specific small problem precisely, however small
   Two checks, both required:
   - *Communicable*: explainable in one sentence + one GIF. If it needs a paragraph, it fails.
   - *Worth communicating*: the hook is strong, with evidence (Step 4 signal, a concrete before/after, or a pain point clearly stated by real users in the discussion thread).
2. **单点够垂 (One Sharp Niche)**: specific scene and audience; does one job, no bloat.
3. **人机分工克制 (Restrained Human–AI Split)**: AI does the tedious part; the human keeps clean, tactile control over what matters.
4. **可加强空间 (Room to Strengthen)**: the original leaves visible gaps where the PM's judgment can add value (see the enhancement menu in Step 6).

**Bonus (not a gate) — 界面贴合任务 (Interface Fits the Task)**: open-ended exploration may suit chat; structured, spatial, or visual output suits direct manipulation. Credit products whose interface matches the task shape. Do not reject a product just for using chat.

**Effort rules** (for the feasibility estimate):
- Identify the **single hardest part** of the core loop and estimate it first; the total cannot be smaller.
- Add at least +2 days each for: scheduled/background jobs, crawling arbitrary sites (JS rendering, anti-bot), persistent storage with accounts, third-party OAuth, real-time multi-user sync.
- If the MVP is only feasible by scripting the AI part, give both "scripted demo" and "real AI" estimates.
- Anything beyond ~7 days of real-AI work fails feasibility.

### Step 6: Output

Write in Chinese. Two sections.

#### Section 1 — Clone Cards (3–5 picks, fewer if few pass)

Prefer the hook type the user has fewest of (Step 0), and avoid a batch where every pick has the same hook type.

```markdown
## 本期精选（共 N 个 · 时间窗：YYYY-MM-DD ~ YYYY-MM-DD）

### 1. <项目名> — <一句话核心价值>
- **直达链接**：[原帖/讨论](URL) · [在线 Demo / 官网](URL) · [GitHub](URL)（只保留本次实际打开核实过的链接；附发布日期与外部信号）
- **钩子类型**：视觉 / 交互 / 功能 —— <一句话 + 一个 GIF 会拍什么>
- **它实际在做什么**：2 句话，只根据抓取到的页面写；未核实的标注（未核实）
- **Why AI**：输入什么 → AI 做什么 → 输出什么；去掉 AI 还剩什么
- **评分**：10 秒 Aha ✓/✗ · 单点够垂 ✓/✗ · 人机分工 ✓/✗ · 可加强空间 ✓/✗ · 界面贴合任务（加分）✓/–（每项一句证据）
- **复刻可行性**：`难度：★☆☆ ~ ★★★` | `预计 MVP 周期：X 天` | `核心技术/API：...`
  - **最难的一块**：最可能卡住的环节，以及它为什么决定工期
- **PM 加强方向**（从下方菜单选 1~2 项，写成具体改法）：
```

**Enhancement menu** (where the portfolio piece shows judgment, not just cloning):
- **为犯错而设计 (Design for Failure)**: make model errors visible and cheap to fix — confidence cues, sources, undo, editable intermediate results.
- **边界放对位置 (Put the Boundary Right)**: let the AI take what it does reliably and put a human check where errors are costly. Reference: [AI Application Capability Boundary Methodology](https://github.com/lucyli-lpl/ai-pm-fieldbook/tree/master/methodology).
- **换一个更垂的场景 (Sharper Niche)**: the same core loop aimed at a narrower audience with a more concrete pain point.
- **细节手艺 (Craft)**: streaming, waiting states, empty states, microcopy, first-run experience.

#### Section 2 — 视觉校准（3–5 items from Track B）

The purpose is taste training through external feedback. Pick items with clear curation signals, ideally in categories close to the user's portfolio, and include at least one that looks polished but is generic (a likely "looks premium but ordinary" contrast) without labeling which one.

```markdown
## 视觉校准（先判断，再展开看外界评价）

### A. <名称> — [链接](URL) · 类别：<工具 / 个人站 / AI 产品 / …>
你的判断（一句话）：____

<details><summary>外界评价与拆解</summary>

- 外部信号：<Godly 收录 / Awwwards SOTD / PH #1 / 收藏比 0.4 …>
- 好在哪 / 平庸在哪：2~3 条具体手法（配色、字体、留白、动效、信息层级）
- 可迁移到你的作品：<一句话>
</details>
```

#### Closing

End with one line: recommend the single best clone pick for this weekend (weigh completion odds and how much finishing it shows AI product judgment), then ask the user to:
1. Fill in their one-line verdicts for the visual calibration items — after they reply, give feedback on where their judgment matched or diverged from the external signals and why, then append each verdict to `taste-profile.md` (喜欢 or 不喜欢 by their call, their exact words).
2. Choose: (a) PRD + MVP spec for a pick, or (b) append this batch to `scout-history.md`.
