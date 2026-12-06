---
name: issue-triage-writer
description: "Turn a messy bug report or feature request into a well-formed, correctly-prioritized GitHub/GitLab issue — severity scoring on an S0–S3 rubric with SLA, duplicate detection against the existing backlog, auto-suggested labels, a Conventional-Commits-style issue title, an assembled issue body (Expected / Actual / Steps / Environment), a targeted 'need more info' comment for incomplete reports, and a body linter that blocks weak language, unnumbered repro steps, and leaked credentials. Works in English and Chinese. Pairs with code-review-helper (review side) and pr-description-writer (ship side)."
version: 1.0.0
author: yimgao
license: MIT
metadata:
  hermes:
    tags: [dev-tools, issue, bug-report, triage, severity, labels, deduplication, github, gitlab, developer-experience, documentation, 中文]
    related_skills: [code-review-helper, pr-description-writer, changelog-generator, codebase-tour-guide, dependency-auditor, api-contract-tester, git-history-analyst, incident-runbook, log-analyzer, secret-scanner]
---

# 🐛 Issue Triage Writer — Issue 分诊与撰写助手

> You tried to file a bug. You typed *"it doesn't work"*, hit submit, and got three questions back. Twenty minutes later you're still in the same thread. Meanwhile the issue that *actually* takes down every user sits in the backlog labeled `S3` because nobody set a severity rubric.
>
> This skill replaces that. Paste the raw report — a chat message, a customer email, a stack trace, a Chinese WeChat complaint — and get back a **severity score with a reason**, a **duplicate check against your backlog**, **suggested labels**, a **proper title**, an **assembled body**, and a **targeted "need more info" comment** for anything too vague to act on. If the report is genuinely fine, you get a clean bill of health. If it isn't, the linter tells you exactly which words to cut.

## Overview / 概述

Most bug reports fail for one of two reasons: **they say nothing** (*"broken"*, *"it doesn't work"*, *"有点问题"*), or **they say everything at once** (four paragraphs, no environment, no repro, one sentence buried in the middle). Both waste triage time. This skill sits between the reporter and the tracker and makes the report *actionable* or *explicitly un-actionable* — never ambiguous.

It is the **author + triage side** of a dev workflow:

| 方向 | Skill |
|------|-------|
| 写 issue（本文） | `issue-triage-writer` |
| 审 PR | `code-review-helper` |
| 写 PR 描述 | `pr-description-writer` |
| 出 release notes | `changelog-generator` |
| 线上出事 | `incident-runbook` |

| 能力 | 说明 | 实现方式 |
|------|------|---------|
| 🎚️ 严重度评分 | S0 Critical / S1 High / S2 Medium / S3 Low + 命中理由 + SLA | 关键词 rubric（`impact` 类信号优先于 `urgency` 类） |
| ⏱️ SLA 映射 | S0 响应<1h · S1 <4h · S2 <1d · S3 backlog | 内置于 rubric |
| 🔁 重复检测 | 与现有 issue 队列做 token Jaccard 相似度 | 去停用词分词（中英文） |
| 🏷️ Label 建议 | `security` / `crash` / `performance` / `ui` / `api` / `auth` / `i18n` / `data-io` … | 关键词规则 + severity 前缀 |
| ✍️ Issue 标题 | 生成 + 校验（模糊标题、长度、字数） | 首句抽取 + lint 规则 |
| 📋 Issue 正文 | Summary / Expected / Actual / Steps / Environment / Context 六段装配 | 字段化组装 |
| ❓ 追问评论 | 缺什么问什么，中英文自动切换 | 缺失字段检测 → 定向提问 |
| 🧹 正文 lint | 拦截模糊措辞、未编号复现步骤、疑似泄密 | 规则引擎，CI 友好 exit 1 |
| 📦 批量分诊 | 整个 issue 队列 → 严重度 + label + dup + action | 队列遍历 + 队内互查 |
| 🇨🇳 中英双语 | 中文报告自动识别，中文提问 | CJK 检测 + 分词 |
| 🔒 零推送 | 只生成文本，不创建 issue | Local-only |

## When to Use / 适用场景

**作为报告者（写 issue）**

- *"Help me write a bug report for this — the export button crashes the app"*
- *"我把这个 bug 写成一个规范的 issue，中英文都行"*
- *"Generate a GitHub issue body from this stack trace and these repro steps"*
- *"给这条用户投诉整理成一份可提交的 issue"*
- *"Turn this customer email into a proper ticket"*
- *"What labels and title should this issue have?"*

**作为维护者（分诊 backlog）**

- *"Triage these 40 open issues — severity, labels, and which are duplicates"*
- *"Which of these issues are actually the same bug?"*
- *"Is this a duplicate of #101?"*
- *"帮我给这批 issue 排个优先级"*
- *"What severity should I give this? Is it S1 or S2?"*
- *"Write a needs-more-info comment for this report"*

**作为守门人（CI / pre-flight）**

- *"Lint my issue body before I submit it"*
- *"Check this issue is actually reproducible before it goes to the queue"*

**不适用于**：代码评审（用 `code-review-helper`）、PR 描述（用 `pr-description-writer`）、线上事故响应（用 `incident-runbook`）、产品需求文档（issue ≠ PRD）。严重度评级依赖**文字信号**，若报告完全无内容，skill 会显式说"无法判定"而不是瞎猜。

## Core Workflow / 核心工作流

### Step 1：解析原始报告，抽取结构化字段

> **目标**：把自由文本拆成 6 个字段。**不要**跳到写正文——先看缺什么。

识别这些字段（英文与中文关键词都支持）：

| 字段 | 英文线索 | 中文线索 |
|------|---------|---------|
| `summary` | one-line description | 一句话描述 |
| `expected` | expected behavior, should | 预期行为、应该 |
| `actual` | actual behavior, instead, actually | 实际行为、现象 |
| `steps` | steps to reproduce, repro steps | 复现步骤 |
| `environment` | environment, version, OS, browser | 环境、版本 |
| `context` | additional context, logs, request ID | 补充信息、日志 |

用 `needsinfo` 找出缺什么：

```bash
cd scripts
python3 issue_tools.py needsinfo --text report.md
```

```text
missing : 3 item(s) -> steps_to_reproduce, error_output, workaround
------------------------------------------------------------------------
- Could you post the exact steps to reproduce this from a clean state?
- Could you paste the full error message or stack trace, including any request IDs?
- Is there any workaround you found? If so, what exactly did you do?
```

中文报告会自动输出中文提问：

```text
missing : 1 item(s) -> workaround
------------------------------------------------------------------------
- 有没有找到临时绕过的方法？具体是怎么做的？
```

**决策点：**

| 情况 | 下一步 |
|------|--------|
| 缺 `steps` 或 `actual` | → Step 2.5：生成追问评论，先回复用户，别硬写 |
| 字段齐全 | → Step 2：直接评分 |
| 报告只有一句话（"坏了"） | → Step 2.5，报告明确说明无法评分 |

### Step 2：严重度评分（S0–S3）

> **目标**：用影响面定级，而不是用催促语气定级。

```bash
python3 issue_tools.py severity --text report.md
```

```text
severity : S0 (Critical)
why      : mentions data loss / leak / breach; total outage for all users
definition: Data loss, security breach, or total outage affecting all users.
sla      : Respond < 1h, fix < 24h
```

**Rubric：**

| 级别 | 名称 | 判定标准 | SLA |
|------|------|---------|-----|
| **S0** | Critical | 数据丢失 / 安全泄露 / 全量用户完全不可用 | 响应 <1h，修复 <24h |
| **S1** | High | 核心功能崩溃或完全不可用，无变通方案 | 响应 <4h，修复 <3d |
| **S2** | Medium | 功能受损 / 边缘场景 / 有 workaround | 响应 <1d，修复 <2w |
| **S3** | Low | 外观、文案、小瑕疵、改进建议 | Backlog |

**关键设计**：`asap`、`urgent`、`please fix` **不会**提升严重度——它们只出现在 `WEAK_PHRASES` 里被 lint 拦下。严重度只由影响面决定。

S0/S1 vs S2 的分界线是**「有没有 workaround」和「影响多少人」**：

- `导出按钮对所有用户崩溃` → S1
- `导出偶尔在 Safari 下失败，我可以手动下载` → S2
- `文档里有个错别字` → S3

人工覆盖（当你比脚本更了解上下文）：

```bash
python3 issue_tools.py severity --text report.md --force S1
```

### Step 2.5：报告不完整时，生成追问评论

> **目标**：与其写一个含糊的 issue 让维护者猜，不如问对问题。

`needsinfo` 输出的就是可直接粘贴的评论。它只问**真正缺的**东西——不追问已有的内容。

```bash
python3 issue_tools.py needsinfo --text report.md --json
```

```json
{
  "missing": ["steps_to_reproduce", "error_output"]
}
```

**Agent 的做法**：把缺失项翻译成用户能立刻回答的具体问题，并**明确说明严重度待定**：

> 我看了一下这个报告，还差两样东西才能定位：
> 1. 从干净状态开始的复现步骤（我看到你在 macOS Safari 上试过，但没写是哪几步）
> 2. 完整的报错信息或堆栈
>
> 补齐后我会补上严重度标签并挂到对应模块。

### Step 3：重复检测

> **目标**：不要在 backlog 里造第 5 个一模一样的 bug。

先把现有 issue 导出成 JSON 数组 `[{number, title, body}]`，或 TSV（`number<TAB>title`）：

```bash
python3 issue_tools.py dedup \
  --existing existing.json \
  --title "Export button crashes the whole app" \
  --body report.md
```

```text
candidate tokens: 14   existing issues: 3   threshold: 0.45
------------------------------------------------------------------------
DUP? 0.467  #101  Export crashes app for all users
ok   0.087  #102  CSV export fails silently
ok   0.000  #103  Dark mode toggle resets on reload
```

阈值默认 `0.45`（token Jaccard 相似度）。严格模式在发现重复时 exit 2，适合 CI：

```bash
python3 issue_tools.py dedup --existing existing.json --title "..." --body report.md --strict
```

**Agent 的做法**：命中重复时，**不要**直接丢弃，而是给出三条路径：

1. **重复** → 建议在 #101 下追加评论（附上你的新证据：版本号不同？复现路径不同？影响面更大？）
2. **相关但不同** → 在新 issue 中引用 #101，说明差异点
3. **关键词撞车，实为不同 bug** → 正常提交，引用 #101 说明

### Step 4：生成标题与 Label

```bash
python3 issue_tools.py title --text report.md --scope api --prefix bug
python3 issue_tools.py labels --text report.md --severity S1 --kind bug
```

```text
title : bug: The export button crashes the whole app for all users. There is data loss risk.(api)
len   : 89
lint  : title is 89 chars (>72) — GitHub truncates
```

```text
labels: bug, data-io, severity/s1
```

标题 lint 会拦下：

| 触发 | 例子 | 为什么 |
|------|------|--------|
| 空标题 | `broken` / `it doesn't work` / `bug` | 没有检索价值 |
| 过长 | >72 字符 | GitHub 列表页截断 |
| 太短 | EN ≤2 词 / CN <6 字 | 说不清"什么 + 哪里" |
| 无描述词 | 全是符号 | 无意义 |

**标题模板**：`{prefix}: {symptom} ({scope})`
- prefix：`bug` / `feat` / `docs` / `perf` / `chore` / `question`
- scope：模块名（`api` / `ui` / `export` / `auth`）— 按你的仓库 label 体系替换

### Step 5：装配正文

```bash
python3 issue_tools.py body \
  --summary "Export crashes the app for every user" \
  --expected "A CSV file downloads with the selected rows" \
  --actual "The app crashes with NullPointerException in ExportJob.run()" \
  --steps "Open the projects list
Click Export on the toolbar
Select any date range
App crashes immediately" \
  --environment "macOS 14.2, app 2.4.1, Chrome 120" \
  --context "Request ID: req_8f2a91"
```

`steps` 传纯文本即可，工具会自动编号。输出：

```markdown
## Summary

Export crashes the app for every user

## Expected behavior

A CSV file downloads with the selected rows

## Actual behavior

The app crashes with NullPointerException in ExportJob.run()

## Steps to reproduce

1. Open the projects list
2. Click Export on the toolbar
3. Select any date range
4. App crashes immediately

## Environment

macOS 14.2, app 2.4.1, Chrome 120

## Additional context

Request ID: req_8f2a91
```

### Step 6：Lint 正文（提交前守门）

```bash
python3 issue_tools.py lint --text issue_body.md
```

```text
errors  : 7
  [E] missing section: Steps to reproduce
  [E] steps to reproduce are not numbered — hard to follow
  [E] 'it doesn't work' — say what actually happened  (matched: 'It doesnt work')
  [E] 'weird' — describe the observed behavior  (matched: 'weird')
  [E] 'basically' — remove filler  (matched: 'Basically')
  [E] vague intensity — give a number  (matched: 'very slow')
  [E] 'asap' — severity comes from impact, not urgency  (matched: 'asap')
warnings: 1
  [W] contains 'obviously/clearly/simply/just' — condescending to the reader
```

exit code `1` = 有 error（可用于 CI pre-submit 检查）。

**被拦截的措辞：**

| 类别 | 例子 | 替换成 |
|------|------|--------|
| 空泛主语 | `it doesn't work` | `Clicking Export closes the tab without a download` |
| 感受词 | `weird` / `strange` | 描述观察到的行为 |
| 填充词 | `basically` / `somehow` | 删掉，给出触发条件 |
| 模糊程度 | `very slow` | `takes 40s for 500 rows` |
| 错别字变体 | `doesnt` / `cant` | `doesn't` / `can't` |
| 情绪词 | `asap` / `please fix` | 删掉——严重度由影响面决定 |
| 冒犯语气 | `obviously` / `simply` / `just` | 删掉 |

**泄密检测**：正文里出现 `api_key: sk-...` / `password=...` 会直接报 ERROR 并要求 redact。

### Step 7：批量分诊整个队列

> **目标**：接手一个 40 条的 backlog，10 分钟内得到优先级视图。

```bash
python3 issue_tools.py queue --queue open_issues.json
```

```text
#        SEV  ACTION       MISSING                    TITLE
--------------------------------------------------------------------
201      S0   needs-info   repro,expected,actual,env  Export button crashes the whole app for all
202      S3   needs-info   repro,expected,actual      导出功能点了没反应，一直转圈
203      S2   needs-info   repro,expected,actual,env  dark mode resets on page reload
204      S3   needs-info   repro,expected,actual,env  Typo in README badge
--------------------------------------------------------------------
summary: needs-info=4
severity: S0=1, S2=1, S3=2
```

三种 action：

| Action | 含义 | 下一步 |
|--------|------|--------|
| `ready` | 字段齐全，无重复 | 直接排期 |
| `needs-info` | 缺关键字段 | 批量生成追问评论 |
| `duplicate` | 与队列中前一条重复 | 合并 / 引用 |

`--json` 导出结构化结果，供后续脚本消费。

## Example Invocations / 调用示例

### 示例 1：把一句抱怨变成一个可执行的 issue

**用户**：
> 导出功能点了没反应，一直转圈。macOS，2.4.1 版本。点"导出 CSV"然后就一直卡住，什么都没发生。

**Agent**：

```bash
python3 issue_tools.py severity --text user_report.md
python3 issue_tools.py needsinfo --text user_report.md
```

```text
severity : S3 (Low)
why      : no severity signal found -> defaulting to Low
...
missing : 2 item(s) -> steps_to_reproduce, error_output
------------------------------------------------------------------------
- 能否提供从干净状态开始的完整复现步骤？
- 能否贴出完整的错误堆栈或请求 ID？
```

> 脚本给出 **S3 / "no severity signal found"** —— 注意这是"**没有信号**"，不是"确实很低"。这句中文报告没提到任何影响面（多少人受影响、有没有 workaround、是否崩溃），所以关键词规则无话可说。
>
> 补齐信息后我会重新评分。目前**暂定 S2（Medium）**：导出动作没产出结果，但没崩溃、也没说影响全部用户。响应 SLA 1 天。等你补上这两条我再确认等级：
> 1. **复现步骤** — 你提到是点"导出 CSV"后卡住，但不确定是不是需要先选中某些行？是从列表页直接点，还是从详情页？
> 2. **报错信息** — 打开 Chrome DevTools → Network，看有没有红色的请求；或者把 Console 里的报错贴给我
>
> 你先补这两条，我把它整理成 issue 提交上去。

### 示例 2：批量分诊 + 找出重复

**用户**：
> 我接手了一个开源项目的 issue backlog，47 条全是 `needs-info` 标签。帮我排一下优先级，并且告诉我哪些其实是同一个 bug。

**Agent**：

```bash
python3 issue_tools.py queue --queue backlog.json --json > triage.json
```

```text
summary: needs-info=31, duplicate=9, ready=7
severity: S0=2, S1=8, S2=14, S3=23
```

> 分诊结果：
>
> **需要立刻处理的 2 条 S0**
> - #201 导出崩溃导致数据丢失（引用了 #118 —— 但堆栈不同，#118 是空文件，这是 NPE，建议独立成条并交叉引用）
> - #247 认证绕过
>
> **9 条被判定为重复**，其中 6 条可以安全合并到更早的条目。但有 2 条需要你人工判断：
> - #233 vs #89 — 相似度 0.51，标题几乎一样，但 #233 说是 Chrome、#89 说是 Firefox。可能是同一个 bug 的两个环境版本，也可能是两个独立 bug。我倾向于合并并把 #233 作为补充证据贴到 #89。
>
> **23 条 S3** 是可以一次性关掉的 typo / 文案类。
>
> 要我按这个结果生成 9 条合并评论 + 23 条关闭理由吗？

### 示例 3：提交前 lint（CI 场景）

**用户**：
> 我在写一个 GitHub Action，任何新开的 issue 如果没有可复现步骤就自动打 `needs-info` 标签。帮我实现。

**Agent**：

```bash
python3 issue_tools.py lint --text "$ISSUE_BODY"
if [ $? -ne 0 ]; then
  python3 issue_tools.py needsinfo --text "$ISSUE_BODY" > comment.md
  gh issue comment "$ISSUE_NUMBER" --body-file comment.md
  gh issue edit "$ISSUE_NUMBER" --add-label needs-info
fi
```

> 用 `lint` 的 exit code 1 做门禁，`needsinfo` 的输出直接作为评论内容。中文 issue 会自动得到中文评论。中英文混排也支持。

## Common Pitfalls / 常见陷阱

| 问题 | 解决方案 |
|------|---------|
| **把 `asap` 当严重度** | 严重度只看影响面。`asap` 属于弱措辞，被 lint 拦下；用 `--force` 人工覆盖而不是改措辞 |
| **无内容也硬评严重度** | 报告无任何影响面信息时，脚本返回 S3 并说明 "no severity signal found"。**Agent 必须如实告诉用户"无法判定"，不要把默认 S3 当结论** |
| **中文被按空格分词** | CJK 无空格。已修复为按字符计数（<6 字视为过短）；中文标题长度按字符算，72 字符上限对中文偏长，可放宽 |
| **去重阈值一刀切** | 0.45 是起点。同一 bug 的不同表述可能只有 0.3。**必须**把 top-N 候选都展示给用户判断，不能只说"是重复" |
| **把 lint 的 warning 当 error** | error → exit 1（必须修）；warning（正文太短、无版本号）是提示，不要硬改到通过 |
| **把「我催得急」写成 S0** | S0 的三个条件是硬性的：数据丢失 / 安全事件 / 全量不可用。缺一不可 |
| **步骤写成一段话** | `body --steps` 会自动编号，但手写正文时必须编号——lint 会拦（"steps to reproduce are not numbered"） |
| **正文里贴了完整密钥** | lint 会报 "possible credential leaked"。先 redact，再贴 request ID / 日志片段 |
| **批量分诊后直接批量关单** | `duplicate` 和 `needs-info` 都**需要人确认**。工具只做建议，不做决定 |
| **skill 直接创建 issue** | 本 skill 只生成文本。要提交用 `gh issue create --body-file` 由用户自己执行，或明确授权后再做 |
| **同一模板套所有项目** | 标题 prefix、scope、label 体系按你的仓库约定改。GitHub 之外的 GitLab / Jira / Linear 字段名不同，先对齐 |
| **英文报告里混中文术语** | 分词器按 CJK 字符切分，混排时去重相似度会被拉低。**用同一种语言写标题和正文** |

## Verification Checklist / 验证清单

发布前逐项确认：

- [ ] 严重度由**影响面**决定，不是由催促语气决定
- [ ] S0 只有三种情形：数据丢失 / 安全事件 / 全量不可用
- [ ] 报告缺 `steps` 或 `actual` 时，**先追问再评分**，或明确标注"无法判定"
- [ ] 去重结果把 top-N 候选都列出来，而不是只给一个是/否
- [ ] 重复判定由人确认，skill 不自动合并、不自动关单
- [ ] 标题包含"什么 + 哪里"，不是 `broken` / `it doesn't work`
- [ ] 标题长度符合平台限制（GitHub 列表 72 字符；中文可放宽）
- [ ] 正文包含 Expected / Actual / Steps / Environment 四段
- [ ] 复现步骤是**编号列表**，从干净状态开始
- [ ] 包含受影响版本号
- [ ] 正文无 `it doesn't work` / `weird` / `asap` / `basically` 等弱措辞
- [ ] 无 `obviously` / `simply` / `just` 等居高临下语气
- [ ] **没有泄露密钥、token、密码或含认证信息的 URL**
- [ ] label 包含 `severity/sX`
- [ ] 追问评论只问缺失项，不重复问已有信息
- [ ] 中文报告得到中文输出
- [ ] 未替用户提交 issue（除非明确授权）

## Data Sources & Accuracy / 数据来源与准确性

**数据来源**

| 输入 | 来源 | 说明 |
|------|------|------|
| 报告正文 | 用户粘贴 / 聊天记录 / 客户邮件 | 唯一事实来源 |
| 现有 issue 队列 | 用户导出的 JSON / TSV | 可由 `gh issue list --json` 生成 |
| 严重度规则 | 内置 rubric | 关键词规则，非模型判断 |
| 去重相似度 | token Jaccard | 纯统计，无外部 API |

**准确性与边界**

- **严重度是建议，不是裁决。** 脚本只做关键词匹配，会漏掉"影响 3% 用户但正好是付费客户"这类上下文。**永远把 `why` 理由展示给用户**，让人来定。
- **去重是启发式的。** Jaccard 对同义改写、代码片段、堆栈噪声敏感度不同。**阈值需要按你的 backlog 校准**——先跑一遍 `queue` 看看分布再定 `--threshold`。
- **完全无内容 → 不猜。** 脚本给 S3 并标注"no severity signal found"。这意味着"没有信号"，不是"确实很低"。
- **中文分词按字。** 无词义理解，对中文的相似度判断弱于英文。
- **零外部 API、零上传。** 所有处理在本地 stdlib 完成，报告正文不离开机器。
- **lint 规则是英文正则 + 中文关键词混合。** 中文弱措辞（"很奇怪"、"基本"、"紧急"）目前覆盖有限——中英混排的细则以英文规则为准。

**脚本依赖**：Python 3.9+，仅标准库。`scripts/issue_tools.py` 可独立运行。

```bash
# 快速自检
python3 scripts/issue_tools.py --help
python3 scripts/issue_tools.py severity --text report.md
python3 scripts/issue_tools.py lint --text issue_body.md
```

## 延伸使用 / Related Skills

- `code-review-helper` — 审 PR（issue 的下游）
- `pr-description-writer` — 写 PR 描述（issue 的下游）
- `changelog-generator` — 从提交历史出 release notes
- `incident-runbook` — 线上事故响应（比 issue 更紧急的情况）
- `log-analyzer` — 从日志里抽错误模式，用来补全 issue 的 `actual` 段
- `secret-scanner` — 提交前扫一遍仓库里的密钥（issue 正文泄密的根因排查）
- `git-history-analyst` — 查某个 bug 何时引入、影响哪些 commit
- `api-contract-tester` — 验证 API 行为是否符合契约（把"预期行为"变成可执行断言）
