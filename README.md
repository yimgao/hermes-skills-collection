# 🧩 Hermes Skills Collection

A curated collection of reusable [Hermes Agent](https://hermes-agent.nousresearch.com) skills, organized by category. Each skill provides a structured workflow that Hermes can follow to complete complex tasks.

**129 skills · 19 categories**

---

## 📁 Structure

```text
hermes-skills-collection/
├── meta/              ← 技能中心 (1)
├── research/          ← 市场调研类 (6)
├── web-analysis/      ← Web 技术分析类 (3)
├── monitoring/        ← 定时监控类 (3)
├── business/          ← 商业计划类 (4)
├── career/            ← 求职求职类 (8)
├── communication/     ← 沟通写作类 (5)
├── data-analysis/     ← 数据分析类 (6)
├── content-creation/  ← 内容创作类 (10)
├── dev-tools/         ← 开发工具类 (10)
├── devops/            ← CI/CD 与自动化类 (3)
├── ai-tools/          ← AI 工具类 (6)
├── learning/          ← 学习规划类 (4)
├── lifestyle/         ← 生活出行类 (23)
├── utility/           ← 系统工具类 (9)
├── finance/           ← 个人财务类 (8)
├── security/          ← 安全审计类 (4)
├── legal/             ← 法律合同类 (2)
└── productivity/      ← 专注力与时间管理类 (13)
```

---

## 📦 Skills

### 🧩 Meta

| Skill | Description | Install |
|-------|-------------|---------|
| **skill-hub** | Discover which skill to use for any task. Lists all skills with triggers and recommendations. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/meta/skill-hub/SKILL.md) |

### 🔬 Research

| Skill | Description | Install |
|-------|-------------|---------|
| **local-competitive-analysis** | Analyze local competitors. Auto IP location. SWOT + market gap. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/research/local-competitive-analysis/SKILL.md) |
| **competitor-news-monitor** | Track competitor news, launches, funding. Pairs with cron. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/research/competitor-news-monitor/SKILL.md) |
| **arxiv-paper-summarizer** | Summarize arXiv papers. English/中文. Batch + cron. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/research/arxiv-paper-summarizer/SKILL.md) |
| **fact-checker** | Verify any claim before you share it — numbers, quotes, dates, news, scientific statements against primary sources. Returns VERIFIED / DISPUTED / FALSE / UNVERIFIABLE verdict card with cited sources and suggested rewrite. Built for Twitter, newsletter, investor memos, slides. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/research/fact-checker/SKILL.md) |
| **restaurant-site-finder** | Find optimal US cities for a restaurant. Population, demo, competitors, rent, growth. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/research/restaurant-site-finder/SKILL.md) |
| **site-selection-pipeline** | End-to-end site selection: demographics → competition → financial model. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/research/site-selection-pipeline/SKILL.md) |

### 🌐 Web Analysis

| Skill | Description | Install |
|-------|-------------|---------|
| **tech-stack-detector** | Detect frameworks, CDN, hosting, analytics from any URL. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/web-analysis/tech-stack-detector/SKILL.md) |
| **seo-auditor** | Full on-page & technical SEO audit — meta tags, headings, schema, robots.txt, social tags, performance indicators. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/web-analysis/seo-auditor/SKILL.md) |
| **accessibility-auditor** | WCAG 2.1 A/AA/AAA audit from any URL — alt text, color contrast, ARIA, semantic HTML, form labels, heading order, focus indicators, keyboard nav. Pass-rate per principle, severity-ranked findings + paste-ready fix snippets. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/web-analysis/accessibility-auditor/SKILL.md) |

### 📊 Monitoring

| Skill | Description | Install |
|-------|-------------|---------|
| **product-pricing-tracker** | Track pricing changes. Baseline + cron. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/monitoring/product-pricing-tracker/SKILL.md) |
| **website-health-monitor** | Monitor uptime, SSL expiry, DNS, response time, content changes. Cron-ready. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/monitoring/website-health-monitor/SKILL.md) |
| **ai-cost-tracker** | Log LLM API spend per provider/model/project by chat — daily/weekly/monthly burn, budget alerts, EOM projection, top-prompt diagnosis. Local JSON, cron-ready. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/monitoring/ai-cost-tracker/SKILL.md) |

### 📊 Data Analysis

| Skill | Description | Install |
|-------|-------------|---------|
| **json-explorer** | Explore complex JSON: schema, depth, types, anomalies. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/data-analysis/json-explorer/SKILL.md) |
| **screenshot-to-report** | Extract data from screenshots/images into structured reports. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/data-analysis/screenshot-to-report/SKILL.md) |
| **git-history-analyst** | Analyze git repos: contributors, churn, hotspots, trends. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/data-analysis/git-history-analyst/SKILL.md) |
| **csv-explorer** | Profile CSV/TSV files: schema, stats, quality, outliers. Python stdlib only. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/data-analysis/csv-explorer/SKILL.md) |
| **time-series-analyzer** | Time series from CSV/JSON — trend (OLS), seasonality (autocorrelation), anomalies (z-score/IQR), change points (CUSUM), Holt forecast, cross-correlation. Pure stdlib. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/data-analysis/time-series-analyzer/SKILL.md) |
| **sql-query-builder** | Turn plain-English into dialect-aware SQL — Postgres / MySQL / SQLite / BigQuery / Snowflake / Redshift. Schema validation, parameter binding, EXPLAIN hints, ORM snippets, slow-query optimization. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/data-analysis/sql-query-builder/SKILL.md) |

### 🛠️ Dev Tools

| Skill | Description | Install |
|-------|-------------|---------|
| **project-scaffolder** | Generate project skeletons from description. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/project-scaffolder/SKILL.md) |
| **api-doc-generator** | Auto-generate API docs from code routes/schemas. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/api-doc-generator/SKILL.md) |
| **code-review-helper** | Structured code review from diffs/PRs. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/code-review-helper/SKILL.md) |
| **env-setup-debugger** | Diagnose project environment issues. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/env-setup-debugger/SKILL.md) |
| **dependency-auditor** | Audit deps: outdated, security vulns, stale lockfiles, unused packages across npm/pip/cargo/go/gem/maven. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/dependency-auditor/SKILL.md) |
| **regex-builder** | Build, debug, explain, and translate regular expressions across PCRE/Python/JS/Go — with 30+ battle-tested patterns and live test harness. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/regex-builder/SKILL.md) |
| **changelog-generator** | Generate CHANGELOG.md from git history — auto-categorize Conventional Commits, per-tag release notes, breaking-change callouts, next-version bump suggestion, Keep-a-Changelog or Conventional output. Zero external deps. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/changelog-generator/SKILL.md) |
| **api-contract-tester** | Validate HTTP APIs against OpenAPI contracts: status/schema/header checks, breaking-change detection, safe CI reports. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/api-contract-tester/SKILL.md) |
| **codebase-tour-guide** | Take a structured 15-minute tour of any unfamiliar codebase — entry points, module dependency graph, mermaid architecture diagrams, conventions, hotspots, risks, and onboarding playbook. Static read-only analysis, zero execution. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/codebase-tour-guide/SKILL.md) |
| **pr-description-writer** | Turn any branch / diff into a paste-ready PR description — Conventional-Commits title, Why + alternatives, file-grouped changeset, test plan, breaking-change banner + migration, reviewer checklist, CODEOWNERS-driven reviewer pings, 1-line Slack teaser. Adapts to GitHub / GitLab / Bitbucket / Azure DevOps and respects the repo's PR template. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/pr-description-writer/SKILL.md) |
| **issue-triage-writer** | Turn a messy bug report into a correctly-prioritized, well-formed issue — S0–S3 severity scoring with SLA, duplicate detection against the backlog, auto labels, Conventional-style title, assembled body (Expected / Actual / Steps / Environment), targeted "need more info" comment for vague reports, and a body linter that blocks weak language, unnumbered repro steps, and leaked credentials. English + Chinese. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/dev-tools/issue-triage-writer/SKILL.md) |

### ⚙️ DevOps

| Skill | Description | Install |
|-------|-------------|---------|
| **cron-pipeline-builder** | Build automated cron pipelines: chaining, watchdogs, multi-stage workflows. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/devops/cron-pipeline-builder/SKILL.md) |
| **log-analyzer** | Parse, filter, and analyze log files from web servers, apps, syslog, or Docker — extract error patterns, timelines, and root causes using grep/awk/jq/Python. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/devops/log-analyzer/SKILL.md) |
| **incident-runbook** | Structured incident response from chat — severity rubric, triage questions, hypothesis tree, mitigation checklist, status-page drafts, blameless postmortem skeleton. Local Markdown. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/devops/incident-runbook/SKILL.md) |

### ✍️ Content Creation

| Skill | Description | Install |
|-------|-------------|---------|
| **content-repurposer** | One content → Twitter, LinkedIn, 小红书, newsletter. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/content-repurposer/SKILL.md) |
| **xiaohongshu-post-writer** | 小红书爆款笔记生成器. AI 决定标题/内容/标签. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/xiaohongshu-post-writer/SKILL.md) |
| **xiaohongshu-tool** | 小红书浏览器操作 — 搜索/发布/互动. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/xiaohongshu-tool/SKILL.md) |
| **newsletter-digest** | Curated weekly digests. Cron-ready. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/newsletter-digest/SKILL.md) |
| **twitter-thread-writer** | Optimized Twitter threads. ≤280 chars, hook, CTA. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/twitter-thread-writer/SKILL.md) |
| **brand-voice-generator** | Analyze brand communication → voice guide. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/brand-voice-generator/SKILL.md) |
| **report-formatter** | Format analysis reports for sharing. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/report-formatter/SKILL.md) |
| **linkedin-post-generator** | Hook-driven LinkedIn posts. ≤3000 chars, white-space optimized, algorithm-aware CTAs. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/linkedin-post-generator/SKILL.md) |
| **youtube-script-writer** | Retention-engineered YouTube scripts — 8s hook, open loops, pattern interrupts, B-roll cues, SEO metadata bundle. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/youtube-script-writer/SKILL.md) |
| **newsletter-writer** | Author a send-ready original newsletter from chat — voice-locked 5-section template (hook/lead/shorts/deep/sign-off), subject-line A/B, sponsor-slot planning, 4 platform outputs (Substack/Beehiiv/ConvertKit/Mailchimp + plain-text), editorial rubric, recycle ledger. Pairs with brand-voice-generator, content-repurposer, newsletter-digest. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/content-creation/newsletter-writer/SKILL.md) |

### 🧠 AI Tools

| Skill | Description | Install |
|-------|-------------|---------|
| **prompt-benchmarker** | A/B test prompts, score outputs, recommend best. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/ai-tools/prompt-benchmarker/SKILL.md) |
| **model-comparator** | Compare AI models: pricing, context, benchmarks. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/ai-tools/model-comparator/SKILL.md) |
| **llm-output-validator** | Verify LLM output: facts, format, consistency. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/ai-tools/llm-output-validator/SKILL.md) |
| **prompt-library** | Save, version, tag, search & reuse your best LLM prompts — personal prompt manager with local JSON, intent search & 1-line retrieval. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/ai-tools/prompt-library/SKILL.md) |
| **prompt-refiner** | Turn vague/underperforming prompts into effective ones — 6 failure-mode diagnosis, R-T-C-E refactor (Role/Task/Context/Example), output-format & constraint injection, iterate-until-it-works loop. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/ai-tools/prompt-refiner/SKILL.md) |
| **image-prompt-crafter** | Craft production-grade prompts for Midjourney v6 / DALL·E 3 / SDXL / Flux / Ideogram — 5-question intent intake, platform-specific syntax, 7-segment prompt structure, negative prompts, style recipes, batch variations, cost-saving tips. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/ai-tools/image-prompt-crafter/SKILL.md) |

### 💼 Business

| Skill | Description | Install |
|-------|-------------|---------|
| **business-plan-generator** | Generate complete business plans from concept. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/business/business-plan-generator/SKILL.md) |
| **competitor-feature-tracker** | Track 2–5 competitors' features over time — changelog/release-notes diffs, new/removed/deprecated detection, per-competitor feature matrix, gap vs. your product. Local JSON, cron-ready. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/business/competitor-feature-tracker/SKILL.md) |
| **market-sizing** | TAM / SAM / SOM calculations with data sources. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/business/market-sizing/SKILL.md) |
| **pitch-deck-helper** | Structure pitch deck slides for investors. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/business/pitch-deck-helper/SKILL.md) |

### 🎯 Career

| Skill | Description | Install |
|-------|-------------|---------|
| **job-hunt-pipeline** | Full job search pipeline: match → tailor → apply → track. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/career/job-hunt-pipeline/SKILL.md) |
| **salary-negotiation-coach** | Counter-offer scripts, market-rate data, total-comp modeling, equity negotiation, BATNA strategy + freelance rate setting. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/career/salary-negotiation-coach/SKILL.md) |
| **referral-ask-drafter** | Get warm intros without sounding transactional — channel-aware (LinkedIn / email / WeChat / WhatsApp / in-person) ask templates, referrer research, forward-blurb generator, follow-up cadence, yes/no/silence branching, conversion ledger. Pairs with job-hunt-pipeline and personal-crm. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/career/referral-ask-drafter/SKILL.md) |
| **jd-resume-matcher** | Match resume against job description. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/career/jd-resume-matcher/SKILL.md) |
| **resume-tailor** | Customize resume for specific jobs. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/career/resume-tailor/SKILL.md) |
| **cover-letter-writer** | Generate job application cover letters. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/career/cover-letter-writer/SKILL.md) |
| **job-tracker** | Track job applications: company, role, status, notes. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/career/job-tracker/SKILL.md) |
| **performance-review-writer** | Write a self-review / brag doc / promo packet from evidence, not memory — log one-line wins, harvest them from git + OKRs + canvases, score impact by scope × magnitude, run `gaps --level L5` against the next level, generate peer-feedback asks that get answered, and lint out "helped with" / "we" / fake weaknesses. Local JSON, cron-ready. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/career/performance-review-writer/SKILL.md) |

### 💬 Communication

| Skill | Description | Install |
|-------|-------------|---------|
| **email-composer** | Draft professional emails. Business/job/client tone. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/communication/email-composer/SKILL.md) |
| **presentation-helper** | Structure presentations from notes/content. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/communication/presentation-helper/SKILL.md) |
| **meeting-minutes-generator** | Transform raw notes/transcripts into structured minutes with actions & decisions. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/communication/meeting-minutes-generator/SKILL.md) |
| **message-tone-adjuster** | Rewrite any draft message in the right tone — polite, assertive, diplomatic decline, gentle nudge, apology, formal, casual. Chinese/English workplace culture adaptation. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/communication/message-tone-adjuster/SKILL.md) |
| **difficult-conversation-coach** | Rehearse high-stakes conversations before you have them — pay-raise ask, quitting, critical feedback, boundaries with family, breakup, roommate conflict, telling bad news, apologizing. Situation intake (8 Qs), DEAR MAN / NVC / SBI / Radical Candor frameworks, 30-sec opener script, objection prediction, multi-round role-play with escalating pushback (L1→L5), printable conversation card + post-conversation debrief. Local, private. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/communication/difficult-conversation-coach/SKILL.md) |

### 📚 Learning

| Skill | Description | Install |
|-------|-------------|---------|
| **flashcard-generator** | Convert notes/articles into study flashcards. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/learning/flashcard-generator/SKILL.md) |
| **interview-coach** | Practice STAR method interviews with feedback. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/learning/interview-coach/SKILL.md) |
| **study-planner** | Create study plans for exams/certifications. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/learning/study-planner/SKILL.md) |
| **spaced-repetition-coach** | Actually remember what you study — SM-2 review scheduling, chat-based quiz sessions, per-card retention tracking, leech diagnosis, 14-day workload forecast. Local JSON, no Anki required. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/learning/spaced-repetition-coach/SKILL.md) |

### 🏝️ Lifestyle

| Skill | Description | Install |
|-------|-------------|---------|
| **travel-itinerary-planner** | Day-by-day trip plans with budget + logistics. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/travel-itinerary-planner/SKILL.md) |
| **gift-finder** | Personalized gift recommendations. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/gift-finder/SKILL.md) |
| **recipe-generator** | Recipes from ingredients you have. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/recipe-generator/SKILL.md) |
| **fitness-planner** | Weekly workout plans. Goals + equipment based. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/fitness-planner/SKILL.md) |
| **habit-tracker** | Define habits, check in daily, track streaks, get weekly summaries. Local JSON storage. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/habit-tracker/SKILL.md) |
| **personal-crm** | Track people in your life — contacts, meetings, follow-ups, relationship health. Local JSON, zero cloud. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/personal-crm/SKILL.md) |
| **sleep-tracker** | Log sleep via chat, get correlations with caffeine/stress/exercise, weekly reports, personalized sleep hygiene tips. All data local. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/sleep-tracker/SKILL.md) |
| **symptom-diary** | Track symptoms, medications & supplements from chat — severity 1-10, body-system classification, adherence %, flare detection, side-effect flagging, doctor-ready report export. All data local. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/symptom-diary/SKILL.md) |
| **bookshelf** | Track everything you read — books, articles, papers, audiobooks. NL logging, quotes, ratings, reading streaks, pace-to-goal, yearly recap, re-read reminders. All data local JSON. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/bookshelf/SKILL.md) |
| **home-maintenance-tracker** | Log every filter, repair, and service — HVAC, water heater, appliances, gutters, roof. NL logging, cadence scheduling, overdue alerts, warranty tracking, seasonal playbook, annual cost report. All data local JSON. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/home-maintenance-tracker/SKILL.md) |
| **pantry-manager** | Track pantry/fridge/freezer inventory by chat, prioritize expiring food, plan meals from stock, and generate deduplicated shopping lists. Local JSON. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/pantry-manager/SKILL.md) |
| **pet-care-tracker** | Log pet health from chat — vaccines, flea/heartworm preventatives, medications, weight, vet visits, behavior for multi-pet households. Vet-ready export. Local JSON. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/pet-care-tracker/SKILL.md) |
| **plant-care-tracker** | Track every houseplant — watering/fertilizing/repotting cadence, species-aware defaults, growth journal, pest log, propagation pipeline, plant-sitter handoff. Local JSON. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/plant-care-tracker/SKILL.md) |
| **car-maintenance-tracker** | Log vehicle service & ownership from chat — oil/tires/brakes/battery by mileage-or-time cadences, fuel-economy anomaly detection, registration/insurance/warranty tracking, cost-per-mile, dealer-ready service record export. Multi-vehicle, local JSON, privacy-first. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/car-maintenance-tracker/SKILL.md) |
| **weekly-meal-planner** | Generate a 7-day meal calendar from chat — dietary prefs, allergies, weekday time budget, pantry-first priority, variety rules, leftover linkage, consolidated shopping list with aisle grouping + quantity math. Pairs with pantry-manager and recipe-generator. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/weekly-meal-planner/SKILL.md) |
| **renewal-reminder** | Track every expiration & renewal from chat — passport/visa/license/insurance/certs/domain/SSL/warranty/membership. Lead-time-aware renew-by dates, 6-month passport travel rule, tiered reminders, cost history, document checklist. Local JSON, privacy-first. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/renewal-reminder/SKILL.md) |
| **medical-visit-companion** | End-to-end doctor visit companion — pre-visit briefing pack with symptom timeline & smart questions, live appointment mode, post-visit SOAP notes, lab/imaging result decoder, follow-up + refill reminders. Pairs with symptom-diary. Local JSON, privacy-first. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/medical-visit-companion/SKILL.md) |
| **lost-item-recovery** | Emergency response when something important is lost or stolen — passport, wallet, phone, laptop, luggage, keys, car, pet. Ordered 5-min / 1-hr / 3-day playbooks, country-aware hotlines, Find-My orchestration, police-report templates, insurance-claim packet, follow-up scam check. Pairs with renewal-reminder, travel-itinerary-planner, personal-crm, phishing-link-inspector. Local-first. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/lost-item-recovery/SKILL.md) |
| **party-planner** | Plan any gathering end-to-end from chat — birthday, dinner party, holiday, baby shower, housewarming, retirement. Generates theme, guest list, invitations, budget, menu, shopping list with quantity formulas, D-countdown cooking timeline, run-of-show with owners, 3 day-of checklists, post-party thank-yous + teardown. Adapts to size (4 to 80+) and venue (home/park/venue/virtual). Pairs with gift-finder, recipe-generator, weekly-meal-planner, personal-crm. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/party-planner/SKILL.md) |
| **moving-relocator** | Plan any residential move end-to-end from chat — apartment swap, cross-country, or international relocation. Generates 8-week timeline (or compressed 4-week), decluttering plan, room-by-room packing inventory with color labels, mover quote comparison (DIY / pod / hybrid / full-service), 3 day-of checklists (move-out / transit / move-in), 30+ service address-change sweep, utility setup at origin + destination, school / medical / pet transfer packets, hidden-cost audit, and security-deposit-return playbook. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/moving-relocator/SKILL.md) |
| **receipt-vault** | Digitize every paper and email receipt, warranty card, serial number, and proof-of-purchase — searchable vault, warranty-expiry warnings, tax-deductible auto-tagging, insurance-claim exports (homeowners / auto / travel), move-in / move-out inventory packet, return-window countdown, depreciation-aware valuation. Local-first JSON, OCR pipeline, 18 default categories. Pairs with home-maintenance-tracker, personal-expense-tracker, renewal-reminder, tax-prep-assistant, moving-relocator. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/receipt-vault/SKILL.md) |
| **purchase-advisor** | Decide whether and what to buy — laptops, phones, appliances, cameras, furniture, e-bikes, TVs, gym memberships, any purchase over ~$200. Compares candidates on total cost of ownership (not sticker price), checks whether today's price is genuinely a good deal against your own price history, detects fake discounts, scores specs by what YOU weight, and returns a BUY / FAIR / WAIT / SKIP verdict with a pasteable decision brief. Local JSON, no account needed. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/purchase-advisor/SKILL.md) |
| **entry-requirements-checker** | Pre-flight check for any trip — visa / ETA / e-visa / passport validity / blank pages / vaccinations / transit traps. Records each rule with its first-party official source and a VERIFIED / LIKELY / UNVERIFIED status, computes apply-by deadlines, flags hard blockers (passport inside the 6-month window, missing visa, unmet vaccine rule), and produces a pasteable pre-flight dossier. Never guesses a rule — an unchecked destination is treated as blocked. Local JSON, stdlib-only, no upload. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/lifestyle/entry-requirements-checker/SKILL.md) |

### 🔧 Utility

| Skill | Description | Install |
|-------|-------------|---------|
| **disk-cleanup-advisor** | Scan drive usage, find large files, suggest cleanup. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/utility/disk-cleanup-advisor/SKILL.md) |
| **web-clipper** | Save, organize, search, and retrieve web bookmarks. Local JSON storage. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/utility/web-clipper/SKILL.md) |
| **file-organizer** | Organize cluttered folders by type/date/project. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/utility/file-organizer/SKILL.md) |
| **format-converter** | Convert between data formats (JSON/CSV/XML/YAML). | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/utility/format-converter/SKILL.md) |
| **pdf-toolkit** | Extract text & tables, merge, split, rotate, redact, fill forms, watermark, compress, encrypt — no GUI, no upload. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/utility/pdf-toolkit/SKILL.md) |
| **browser-bookmark-cleaner** | Clean exported browser bookmarks locally: normalize URLs, detect duplicates, audit dead links, suggest tags, and generate a reviewable report without auto-deleting. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/utility/browser-bookmark-cleaner/SKILL.md) |
| **image-batch-toolkit** | Batch-process images from the terminal — compress (50–90%), resize, convert (HEIC/WebP/AVIF/PNG/JPG), generate thumbnails, strip EXIF/GPS, watermark, batch-rename, build contact sheets, and audit folder bloat/duplicates. Pillow + macOS `sips` + `cwebp`, target-size export ("make it under 2 MB"), zero upload. Local-first. Pairs with file-organizer, pdf-toolkit, disk-cleanup-advisor, screenshot-to-report. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/utility/image-batch-toolkit/SKILL.md) |
| **command-journal** | Use when you remember doing something but can't remember the exact command — "how did I do X again?", "what was that ffmpeg flag", "which curl flags did I use for the S3 upload", "what config did I change to fix this 502". Ingests zsh/bash/fish shell history into a local searchable index, keeps a tagged recipe book of commands that worked (title + note + tags + cwd), and returns the exact command with its note and last-used date. Symptom→fix tagging, stale-recipe radar, Markdown cheatsheet export, cron ingestion. Local JSON, stdlib-only, 700/600 perms, zero upload. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/utility/command-journal/SKILL.md) |
| **backup-audit** | Find out whether your personal data is actually protected — before the disk dies, the laptop is stolen, or ransomware hits. Inventories your critical datasets (photos / documents / code / tax records), flags credential files sitting in unencrypted backups, checks each dataset for a real destination and a fresh-enough copy, proves recoverability with a **test-restore**, and scores you against the 3-2-1 rule. Returns a FAIL/PASS coverage table (exit 1 when coverage degrades, cron-ready) plus a pasteable Markdown audit report. Local JSON, stdlib-only, never reads file contents, zero upload. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/utility/backup-audit/SKILL.md) |

### 💰 Finance

| Skill | Description | Install |
|-------|-------------|---------|
| **personal-expense-tracker** | Log expenses by NL, categorize, set budgets, monthly reports — all through chat. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/finance/personal-expense-tracker/SKILL.md) |
| **subscription-manager** | Track recurring subs & free trials, see true monthly burn, get renewal alerts, and find zombie subscriptions you forgot you were paying for. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/finance/subscription-manager/SKILL.md) |
| **net-worth-tracker** | Balance-sheet tracker — log assets/liabilities by chat, monthly snapshots, trend chart, debt-payoff avalanche vs snowball, asset allocation. All local JSON. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/finance/net-worth-tracker/SKILL.md) |
| **tax-prep-assistant** | Year-round US tax assistant — log deductible expenses by chat, auto-categorize Schedule A/C, missed-write-off detector, quarterly-estimate reminders, Schedule preview + document checklist. All local JSON. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/finance/tax-prep-assistant/SKILL.md) |
| **investment-portfolio-tracker** | Track investment positions by chat — buy/sell lots, cost basis, unrealized P/L, target-vs-actual allocation, rebalance suggestions, dividends & interest, tax-loss harvesting candidates. All local JSON. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/finance/investment-portfolio-tracker/SKILL.md) |
| **bill-negotiator** | Lower recurring bills by chat — telecom, insurance, medical, gym, streaming, rent. Industry playbooks, retention-dept routing, anchoring scripts, itemized-bill audits, No-Surprises-Act / IRS-501(r) charity-care citations, win/loss ledger + renewal cron. Pairs with subscription-manager. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/finance/bill-negotiator/SKILL.md) |
| **equity-comp-tracker** | Track employer-granted equity (RSU / ESPP / ISO / NQSO) — vesting calendar, ISO 90-day post-term exercise radar, §83(b) window, ESPP qualifying-disposition rules, AMT modeling, net-liquidation calc, concentration vs net worth. Local JSON, privacy-first. Sister to investment-portfolio-tracker. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/finance/equity-comp-tracker/SKILL.md) |
| **insurance-shopper** | Choose the right insurance policy before you buy — auto, home, renters, health (HMO/PPO/EPO/HDHP), life, disability, pet, umbrella, gear. Decodes dense quote PDFs into a structured table, compares every quote on identical limits (not sticker price), scores coverage against what YOU actually risk, flags disqualifying red flags, and returns a BUY / SKIP verdict with a pasteable decision brief. Local JSON, stdlib-only scripts, zero upload. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/finance/insurance-shopper/SKILL.md) |

### 🔒 Security

| Skill | Description | Install |
|-------|-------------|---------|
| **password-auditor** | Audit password strength, check breaches via HIBP API, generate secure passwords/passphrases, detect reuse. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/security/password-auditor/SKILL.md) |
| **secret-scanner** | Scan codebases & git history for leaked secrets — API keys, tokens, private keys, .env leaks. Risk-classified, commit-pinned local report. Zero upload. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/security/secret-scanner/SKILL.md) |
| **phishing-link-inspector** | Analyze any URL / email / SMS for phishing & social engineering before you click — lookalike domains, brand impersonation, urgency language, link-text vs. href mismatch, attachment danger, optional DNS/whois. Local-first verdict card, zero upload. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/security/phishing-link-inspector/SKILL.md) |
| **privacy-footprint-cleaner** | Take back your personal data from data brokers, search engines, and old accounts — broker opt-out campaign (Spokeo, Whitepages, BeenVerified, Radaris…), Google "Results about you" removals, CCPA/GDPR erasure requests, zombie-account cleanup, quarterly re-check cron. Safety-first mode for stalking/harassment victims. Local tracker JSON, zero upload. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/security/privacy-footprint-cleaner/SKILL.md) |

### ⚖️ Legal

| Skill | Description | Install |
|-------|-------------|---------|
| **contract-reviewer** | Review any contract — NDA, freelance SOW, SaaS TOS, lease, offer letter. Risk-scored redline + missing-protections checklist + email-ready negotiation talking points. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/legal/contract-reviewer/SKILL.md) |
| **contract-drafter** | Draft a balanced first-version contract from chat — NDA, freelance SOW, MSA, partnership, lease addendum, equity advisor letter, influencer deal, content creator, consulting, contractor. 10 templates, role-aware (vendor vs. client flips), jurisdiction-aware, inline red-flag annotations, peer-review checklist. Sister to contract-reviewer. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/legal/contract-drafter/SKILL.md) |

### ⚡ Productivity

| Skill | Description | Install |
|-------|-------------|---------|
| **pomodoro-coach** | Run Pomodoro / deep work sessions from chat — log focus blocks, track distractions, identify your peak hours, daily & weekly focus reports. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/pomodoro-coach/SKILL.md) |
| **weekly-review** | GTD-style weekly review from chat — 7 guided steps (open loops, wins, lessons, role goals, rocks, inbox zero, gratitude). Auto-pulls from pomodoro, habits, sleep, expenses, CRM. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/weekly-review/SKILL.md) |
| **daily-briefing** | Personalized morning brief — weather, calendar, top 3, sleep recovery, habit streak, watchlist moves, news, CRM touch-ups, AI-suggested time-blocked schedule. Cron-ready. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/daily-briefing/SKILL.md) |
| **decision-journal** | Record important decisions before outcomes are known — options, assumptions, evidence, confidence, reversibility, review dates, and calibration. Local Markdown. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/decision-journal/SKILL.md) |
| **calendar-optimizer** | Analyze calendar patterns from ICS / Google Calendar — meeting load, fragmentation, deep-work windows, batch-able meetings. Local analysis, privacy-first. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/calendar-optimizer/SKILL.md) |
| **inbox-triage** | Process email inbox to zero from chat — classify every message by intent (reply_now / reply_later / fyi / receipt / newsletter / notification / spam), draft one-line replies, bulk-archive, surface cold follow-ups, daily focus queue. Local-only, privacy-first. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/inbox-triage/SKILL.md) |
| **meeting-prep-brief** | Generate a one-page pre-meeting brief from chat — attendee dossier from personal-crm, open email threads, last meeting's decisions, suggested agenda, talking points, risks to flag. 5-min setup, local-only, pasteable everywhere. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/meeting-prep-brief/SKILL.md) |
| **daily-shutdown** | Run a 2-minute end-of-day shutdown ritual — close open loops, score the day 1-10, capture tomorrow's first move, log 1-line gratitude. Pairs with daily-briefing, pomodoro, weekly-review. Local JSON, cron-ready. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/daily-shutdown/SKILL.md) |
| **standup-status-updater** | Generate your daily standup in 30s — Yesterday/Today/Blockers synthesized from git log, pomodoro blocks, tasks & calendar. Paste-ready for Slack/Teams/Geekbot async, honest blocker + ask framing, Monday/retro variants. Local-first. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/standup-status-updater/SKILL.md) |
| **draft-tracker** | Never lose a half-written draft again. Catches in-progress emails / blog posts / ideas / DMs the second you park, with stale-draft nudges, resume-in-30s, finish-or-trash audit, and weekly auto-cleanup. Local JSON, privacy-first. Pairs with daily-shutdown, daily-briefing, inbox-triage, message-tone-adjuster. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/draft-tracker/SKILL.md) |
| **quarterly-goals-coach** | Plan, track, and ship 90-day OKRs from chat — set 3-5 objectives per quarter with measurable KRs, weekly confidence check-ins (0-10), traffic-light status (on_track / at_risk / off_track / done / killed), 0.0-1.0 progress scoring, week-6 mid-quarter ship-or-kill audit, end-of-quarter retrospective that seeds next quarter. Silent-decay detection, repeat-KR alerts, cross-skill hooks to weekly-review / standup / pomodoro / bookshelf. Local JSON, privacy-first. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/quarterly-goals-coach/SKILL.md) |
| **deep-work-canvas** | One living Markdown file per project — Goal · Scope · Current Focus · Open Loops · Decisions · Blockers · Parking Lot · Log. `today: <project>` switches the focus pointer, `note:`/`log:`/`decide:`/`block:`/`focus:`/`done:` file anything in one line, end-of-day rolls loops forward, weekly snapshot reports per-canvas velocity across every project. Dormancy radar (14d/30d/90d), Mermaid state diagram, validator + snapshot scripts. Local-first, portable, privacy-first. Pairs with daily-briefing, daily-shutdown, draft-tracker, decision-journal, weekly-review, pomodoro-coach. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/deep-work-canvas/SKILL.md) |
| **document-briefing** | Turn any long document into a cited, actionable briefing — 60-page contract, annual report, policy PDF, deck, paper. Builds a page/slide/line-indexed map of the source, ranks evidence toward your question, writes a BLUF briefing where every claim carries a real locator, then runs an anti-hallucination check that fails on invented page numbers and on quotes that are not verbatim. PDF / DOCX / PPTX / HTML / MD / TXT, bilingual CN-EN, local-only, stdlib-first. Pairs with pdf-toolkit, ocr-and-documents, contract-reviewer, arxiv-paper-summarizer, fact-checker, meeting-prep-brief, decision-journal. | [install](https://raw.githubusercontent.com/yimgao/hermes-skills-collection/main/productivity/document-briefing/SKILL.md) |

---

## 🚀 Usage

```bash
# Install any skill
hermes skills install <raw-url>

# Use
hermes -s skill-hub
```

Then prompt:

> *"What skills do you have?"*
> *"Analyze the ramen market near me"*
> *"What tech stack does stripe.com use?"*
> *"Scaffold a FastAPI project"*
> *"Review my uncommitted changes"*
> *"Summarize arxiv 2401.09670"*
> *"Verify this paragraph before I tweet it"*
> *"Track Notion's pricing"*
> *"Monitor OpenAI this week"*
> *"I have chicken and broccoli — what can I cook?"*
> *"Plan a 4-day trip to Kyoto"*
> *"帮我写一篇小红书笔记"*
> *"帮我申请Google的SDE岗位"*
> *"I got a $165k offer from Stripe — help me counter to $185k"*
> *"Write a LinkedIn post about getting rejected by Y Combinator"*
> *"Set up a cron pipeline: collect news at 7AM, analyze at 7:05, deliver at 7:10"*
> *"Monitor disk space and alert me above 80%"*
> *"I just met Sarah at a meetup, add her to my CRM"*
> *"Who in my network haven't I talked to in 6 months?"*
| *I slept 11pm to 6:45am, felt tired, woke twice*
| *帮我把这条消息改得礼貌一点，我要拒绝客户的砍价*
| *这封催款邮件太冲了，帮我改成正式版*
| *What affects my sleep the most?*
> *Show me my sleep debt this week*
> *Start a 25-min pomodoro on the launch deck*
> *When am I most productive this week?*
> *Sunday review time*
> *Show me my 4-week trend*
> *What keeps showing up as an open loop?*
> *Save this prompt as 'cold-email-v2'*
> *Find my prompt for writing investor updates*
> *Refine this prompt: 'write me something about AI'*
> *Use linkedin-post-formula on: getting rejected by 7 VCs in a row*
> *Show me prompts I never used*
> *Review this freelance SOW — fair deal or red flags?*
> *I got a job offer with broad IP assignment — what should I push back on?*
> *Is this residential lease standard — can I negotiate the deposit clause?*
> *Add Project Hail Mary to my shelf — I just started it*
> *Log a quote from Meditations page 42: "You have power over your mind..."*
| *Generate my 2026 year-end reading recap*
| *Set up my net worth — I have $14k cash, $32k brokerage, $51k 401k, and $1,850 on a credit card*
| *What's my net worth trend over the last 6 months?*
| *Compare avalanche vs snowball for my 3 debts if I throw $500/mo extra*
| *I just changed the furnace filter — 16x25x1 MERV 11, $14*
| *What's due for home maintenance this month?*
| *My water heater warranty expired — what should I do?*
| *Generate my fall home maintenance playbook*
| *Throw this receipt into the vault* (paste image)
| *Log: Sony WH-1000XM5, Best Buy, $399, 1-yr warranty*
| *What warranties are expiring in the next 90 days?*
| *Compile my auto-insurance theft-claim packet*
| *Morning briefing*
| *Give me my daily brief*
| *Plan my Tuesday*
| *"Record why I chose the managed database, then review the decision in 90 days"*
| *"Run an OpenAPI contract test against my staging API and fail CI on breaking responses"*
| *"Logged gpt-4o, project launch-deck, 8200 in / 1400 out"*
| *"What will I spend on AI this month end?"*
| *"Find the 5 most expensive calls this month"*
| *"Set my AI budget to $120/month, alert at 80%"*
| *"What's expiring in my fridge, and what can I cook tonight?"*
| *"Stripe webhooks are 500ing, walk me through the runbook"*
| *"Write a status page update — search latency is 4s for everyone in US"*
| *"Generate the postmortem for last Tuesday's 47-min checkout outage"*
| *Is this a SEV1? 12% of renewals are failing on the Stripe webhook* |
| *Gave Mochi her Heartgard and NexGard, 22.4 lb* |
| *What's overdue across all my pets this week?* |
| *Export Mochi's medical history for boarding next month* |
| *Bean (kitten) just got her FVRCP #2 — log it* |
| *Scan this repo for leaked API keys before I open-source it* |
| *Find which commit introduced my AWS key AKIA...* |
| *Watered the monstera, top inch dry* |
| *Set up a watering cadence for a new snake plant* |
| *Which plants are overdue this week?* |
| *Generate a care card for my plant-sitter, I'm traveling 10 days* |
| *I just propagated 4 pothos cuttings — who in my network would want one?* |
| *Found mealybugs on my hoya, treated with 70% isopropyl* |
| *I'm taking over a Python analytics-pipeline repo — give me a codebase tour* |
| *New intern joining Monday — generate an onboarding playbook from our backend* |
| *Triage my inbox — 47 unread, point at Apple Mail* |
| *What emails do I owe a reply to?* |
| *Show me today's focus queue* |
| *Archive every newsletter older than 30 days* |
| *Draft a 2-sentence reply to the Stripe webhook thread* |
| *Prep me for my 2pm with Sarah Chen — 30 min, project alpha sync* |
| *Brief me for the Acme sales call tomorrow at 10am, 45 min, CFO + CTO* |
| *What's my agenda for the Friday board meeting — what should I have ready?* |
| *Generate a one-page brief for my customer interview with the fintech PM team* |
| *Is this link safe? `http://paypa1-secure-verify.com/signin`* |
| *Analyze this email — is it phishing? I got a "DHL customs fee" notice* |
| *Check this SMS from "USPS" before I click the tracking link* |
| *My address shows up on Spokeo and Whitepages — get me off these sites* |
| *Which data brokers have my info, and how do I opt out?* |
| *File a CCPA deletion request with BeenVerified for me* |
| *Set a cron to re-check my data-broker listings every 3 months* |
| *Plan my meals for next week — 2 people, 30-min weeknights, vegetarian, no peanuts* |
| *I have chicken thighs expiring Tuesday and a CSA box of greens — build my week around those* |
| *周日做一次大采购 + 备菜，给我排 7 天* |
| *I have $80 for groceries this week for a family of 4 — make it work* |
| *Swap Wednesday's dinner for something kid-friendly* |
| *Generate ICS events for the cook slots so I get reminders* |
> *My passport expires 2031-04-20 — add it, and check if I can travel to Thailand in March*
> *What's expiring in the next 60 days?*
> *Check my documents for the Europe trip in June*
> *Shutdown* / *End my day* / *Daily shutdown*
> *What's tomorrow's first move?*
> *Show me my shutdowns this week*
> *Score my day 8 — solid output, two meetings killed flow*
> *Set a cron to run my shutdown at 5:30pm every weekday*
> *5pm ritual — log everything fast*
> *Quiz me on my system-design deck — what's due today?*
> *Add these to my spaced repetition deck and start scheduling reviews*
| *Generate my standup*
| *帮我生成今天的站会更新*
| *Draft my async standup for Geekbot*
| *Monday standup — need to cover Friday's work too*
| *I want to work at Stripe — who in my network could refer me, and what do I actually say?*
| *Draft a LinkedIn DM to my ex-colleague Maya asking for a referral to Notion*
| *Someone at Anthropic liked my post — should I ask for a referral?*
| *I have zero 1st-degree contacts at OpenAI — help me build warm intros in 2 weeks*
| *My referrer said yes — write the email so they can forward my resume in 30 seconds*
| *I asked my old manager 14 days ago and got no reply — follow up or give up?*
| *Show me my referral conversion rate this month*
| *帮我写一条微信，给我前同事老王，问他能不能帮我内推字节后端高级岗*
| *帮我起草一封内推邮件给前上司，问能不能帮我内推 Google*
> *My passport is gone — I'm at Heathrow with an 11h flight home, walk me through what to do*
> *我的钱包在巴塞罗那被偷了，帮我一步一步处理*
> *I left my phone in a Lyft — what do I do first?*
> *Air Canada lost my bag 3 days ago — how do I escalate the claim?*
|> *My laptop was stolen and it had my 2FA seeds — what's the rotation playbook?*
|> *Someone used my credit card after I lost my wallet — help me dispute under FCRA*
|> *Write the PR description for `feat/stripe-retries` against `main`*
|> *I just rebased 6 commits into 1 — generate the PR body from the squashed diff*
|> *We have a `.github/pull_request_template.md` — fill it out from my branch*
> *Draft the GitLab MR for `fix/login-redirect-loop`, mixed CN/EN*
> *Is this PR breaking? Auto-detect and draft the migration section*
> *Help me write a bug report for this — the export button crashes the app*
|| *Triage these 40 open issues — severity, labels, and which are duplicates|
|| *Is this a duplicate of #101? What's the severity?|
|| *Write a needs-more-info comment for this vague report|
|| *Lint my issue body before I submit it|
|| *帮我把这条用户投诉整理成一份规范的 issue|
|| *帮我给这批 issue 排个优先级，标出哪些是同一个 bug|
|> *I've been paying Comcast $189/mo for 3 years — Spectrum quoted me $79 for the same service, can I actually get Comcast to match?*
|> *My car insurance renewal jumped 22% — help me push back with a competitor quote*
|> *I got a $4,200 ER bill with duplicate charges — walk me through the audit*
|> *Draft the Verizon retention call script — I want to lower my cell bill from $135 to $90*
|> *My gym won't let me cancel — what's the law in California?*
|> *Set a cron to re-negotiate my cable bill in 11 months, before the promo expires*
|> *Park: tough reply to Marcus about the late invoice, 3 paragraphs done, send Tuesday*
|> *I started DMing Maya about an Anthropic referral 9 days ago — where did I put that draft?*
|> *Show me drafts I keep avoiding — anything older than 30 days*
|> *Resume the "angry reply to Sarah" draft and soften the tone*
|> *Trash all drafts older than 60 days*
|> *Convert my half-written "notes on small-model evals" to a decision-journal entry*
|> *I'm throwing my mom a 60th birthday dinner for 12 next Saturday — help me plan it end-to-end*
|> *Backyard BBQ for 25 on July 4th, $300 budget, mixed group — make it easy*
|> *Plan a 10-person NYE cocktail party at my apartment, 9pm-1am, $200 budget, decide tonight*
|> *帮我策划一个 8 人的感恩节晚宴，3 个素食者，预算 1500 元*
| Office holiday party for 40, catered, our conference room, 2-hour window — give me a run-of-show |
| Make me a vegetarian-friendly baby shower for 20, 1 guest gluten-free |
| I'm moving August 15, Boston to Austin, 2BR, with a cat, 5 weeks out — give me a full plan |
| Long-distance move — 2BR + 2 teens — employer covers up to $8k, help me maximize |
| 帮我整理一下搬家清单。Shanghai → Singapore, October, 3BR + 1 dog, employer-paid relocation |
| I'm downsizing 3BR → 1BR — how do I decide what stays? |
| I have 3 mover quotes ranging from $1,800 to $4,200 — help me pick without getting scammed |
| Wifi gap: I move in 8 days, what do I do about internet at the new place? |
| My landlord owes me a $2,400 deposit back, hasn't responded in 25 days (CA) |
|Compress this folder of 148 wedding photos so it fits in an email, keep originals
|Convert all the HEIC files in ~/Pictures/listing to JPG and strip the GPS before I post them
|这批产品图太大了，帮我压到每张 2MB 以内，再生成 400px 的方形缩略图
| Help me write issue #47 of my Substack — topic: why I'm killing the 9am standup
| I just launched *Counterweight* — write me the first 3 issues, voice is dry, no emoji
| Generate 5 A/B subject lines for my "async > sync" newsletter
| Where should the Linear sponsor slot go — after-lead, mid, or post-deep?
| 帮我写这周的中英双语 newsletter,主题是「AI 编程工具如何让独立开发者变多」|
| Run an accessibility audit on https://acme.com/launch — pre-launch check, WCAG AA |
| Is stripe.com WCAG compliant? Compare a11y across stripe.com / squareup.com / adyen.com |
| 我们站点用户反馈说屏幕阅读器读不出表单，帮我看是不是缺 label |
> *Generate a weekly cron that pings me if the a11y score drops below 95%*
> *我上周修好了部署，现在又坏了 — 我当时到底跑了什么命令？*
> *Search my shell history for that ffmpeg command I used to compress video*
> *Save this as a recipe: `kubectl --namespace prod rollout restart deployment/api-gateway` — title "restart api gateway in prod", tag it k8s*
> *Which commands do I run most often with kubectl?*
> *整理一下我收藏的命令，导出一份 Markdown cheatsheet*
> *What did I change to fix the nginx 502?*
> *下周要交年度自评了，我完全没记录 — 帮我从 git 里把今年干的事翻出来写成自评*
> *win: 把 checkout p95 从 4.2s 砍到 2.44s，影响整个支付团队*
> *I want to go for L5 — show me what my evidence is missing*
> *这份 62 页的供应商合同周五要签，帮我看看有什么坑，要带页码*
> *Brief me on this 180-page annual report in one page — cite pages, the CFO will check*
> *Extract every payment term, termination right and liability cap from this MSA*
> *扫一下这份 policy PDF，列出所有对我们有约束力的截止日期*
> *What are the obligations I'm taking on, and what does the document NOT answer?*
> *我的照片备份到底靠不靠谱？帮我查一下*
> *勒索软件来了我会不会全没了？我把重要的东西都放在 Dropbox 里*
> *Audit my backup coverage — photos, documents, and code, with a test-restore*
> *Check if my backup is actually restorable, not just present*
> *生成一份备份审计报告，我要发给老板做数据安全合规*
| *Set a cron to warn me if any dataset's backup goes stale*
| *12月去泰国玩10天然后转新加坡回国，帮我查一下入境要求，护照2027年4月到期*
| *我12月25号去印度出差两周，签证来得及办吗？*
| *明年3月全家去泰国，孩子护照下个月才办好——帮我看看有没有问题*
| *转机经卡塔尔要不要过境签？帮我查一下*
| *我的护照只剩5个月有效期了，帮我检查还能去哪些国家*

## Skills 标准格式

每个 skill 遵循 Hermes 标准格式：

```yaml
---
name: skill-name
description: "One-line description of what this skill does"
version: 1.0.0
author: yimgao
license: MIT
metadata:
  hermes:
    tags: [category, keywords]
    related_skills: [other-skills]
---
```

每个 SKILL.md 包含：
1. **YAML frontmatter** — 元数据
2. **Overview** — 技能概述
3. **When to Use** — 什么时候用
4. **Workflow** — 步骤 1/2/3
5. **Common Pitfalls** — 常见陷阱
6. **Verification Checklist** — 验证清单
7. **Data Sources & Accuracy** — 数据来源说明

---

## 📝 License

MIT
