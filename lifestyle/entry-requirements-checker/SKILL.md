---
name: entry-requirements-checker
description: "Use before you book or fly anywhere — a visa, ETA, e-visa, passport-validity, blank-page, vaccination or transit requirement can still stop you at the border. Takes your nationality, destination(s), purpose and dates, checks each one against the official source, records the rule WITH its source and verification status, then computes apply-by deadlines, flags hard blockers (passport expiring inside the 6-month window, missing visa, transit-visa traps, unmet vaccine rules) and produces a pasteable pre-flight dossier. Never guesses a rule — an unchecked destination is recorded as UNVERIFIED and treated as blocked. Local JSON, stdlib-only, no upload."
version: 1.0.0
author: yimgao
license: MIT
metadata:
  hermes:
    tags: [lifestyle, travel, visa, eta, evisa, passport, entry-requirements, border, transit-visa, vaccination, immigration, customes, pre-flight, checklist, deadline, local-first, privacy]
    related_skills: [travel-itinerary-planner, renewal-reminder, medical-visit-companion, symptom-diary, lost-item-recovery, personal-crm, calendar-optimizer, backup-audit, fact-checker, document-briefing, moving-relocator, command-journal]
---

# 🛂 Entry Requirements Checker — 旅行入境要求预检器

> You booked Tokyo in March. At check-in the airline said your passport expires in **4 months** and Japan needs **6**. You could have renewed — the passport was valid until July. Instead you rebooked at a loss, or you didn't fly.
>
> This happens because "do I need a visa?" is **not one question**. It's: visa class × passport validity × blank pages × purpose × duration × transit countries × health rules × your specific passport. Nine variables, each changing on its own schedule, each with its own official source.
>
> **An LLM's memory of visa rules is worthless.** Rules change quarterly, they differ by passport (not by citizenship), and a confident wrong answer costs you a flight. So this skill never answers from memory. It **records what was verified, against which source, on which date** — and treats anything unchecked as a blocker, not a footnote.

## Overview

| 能力 | 命令 / 触发 | 输出 |
|---|---|---|
| 👤 旅客档案 | `traveler --name Lin --nationality CN --passport-expiry 2027-04-20` | 国籍、护照类型/有效期/空白页、疫苗接种史 |
| 🌏 目的地规则 | `dest --destination Thailand --traveler Lin --requirement visa_free --source <url>` | 每国 × 每旅客一条规则，**带来源、来源日期、核验状态** |
| 🧮 规则矩阵 | `matrix` | 全行程的 requirement 矩阵，标 VERIFIED / LIKELY / UNVERIFIED |
| 📅 申请时间线 | `timeline` | 每个需申请项的 apply-by 日期、准备期、剩余天数 / 已逾期 |
| ⛔ 阻断项检测 | `blockers` | 只列真正会拦住你的事；发现 BLOCKER 时退出码 1 |
| 📋 预检档案 | `dossier [--out file.md]` | 可粘贴的 Markdown 档案：矩阵 + 阻断项 + 时间线 + 打印清单 |
| 📖 规则速查 | `rules` | 7 种 requirement class、3 种核验状态、官方查证渠道清单 |
| ✅ 自检 | `selftest` | 18 项确定性检查（日期运算、阻断逻辑、核验门槛） |

**核心原则：一条规则的可信度 = 它的来源，不是它的措辞。** 未经官方渠道核验的规则，一律记为 `unverified`，并按「未通过」处理。

## When to Use

- 订机票 / 订酒店 / 买不可退的票**之前**（尤其长线、多次转机）
- 有人第一次出国，或你的护照刚换过（换了护照，旧签证和旧 ETA 常常失效）
- 护照剩余有效期不足 6 个月，却还有计划中的行程
- 转机国家不确定要不要过境签（换航站楼 / 需提取行李 / 隔夜转机都可能触发）
- 商务签、工作签、留学签 —— 目的不同，规则完全不同
- 带宠物、携带大量样品/设备、随身带药（可能触发额外检疫或申报要求）
- 出境去疫苗要求国家（黄热病证书、脊灰疫苗等，需提前 10 天以上生效）
- 中文场景：`12月去泰国需要签证吗`、`我的护照还能去日本吗`、`转机经卡塔尔要过境签吗`、`帮我查一下去新加坡的入境要求`、`我明年要去印度签证来得及办吗`、`出境清单帮我列一下`

> ❗ **不适用**：已经在境内且只是续签居留 / 更新工作许可 —— 那是移民法问题，不是入境要求。请找当地移民局或持牌律师。

## Core Workflow

### Step 1: 收集「谁、要去哪、什么时候、干什么」

入境要求取决于 **护照** 而非国籍本身，所以旅客档案是第一等公民：

```bash
S=~/dev/skills/hermes-skills-collection/lifestyle/entry-requirements-checker/scripts

# 先看有哪些 requirement class 和官方查证渠道
python3 $S/entry_check.py rules
```

登记旅客（多人就登记多个，用 `--name` 区分）：

```bash
python3 $S/entry_check.py traveler --name Lin \
  --nationality CN \
  --passport-type ordinary \
  --passport-expiry 2027-04-20 \
  --passport-blank-pages 2 \
  --vaccines "yellow fever"
```

**Step 1 必问的四件事**（信息不全就先问，别猜）：

| 问题 | 为什么重要 |
|---|---|
| 持哪国护照？（不是国籍） | 护照不同，规则不同 —— 双国籍用要出行的那本 |
| 去哪个国家？经哪些国家？ | 转机国家是独立的一套要求 |
| 什么目的？待多久？ | 旅游 / 商务 / 工作 / 留学的签证类别不同，停留上限也不同 |
| 护照什么时候到期？几本空白页？ | 6 个月有效期规则 + 签证贴纸要用空白页 |

### Step 2: 逐个目的地查官方来源 —— 这是最不能省的一步

**每个目的地都要单独查**，包括转机国。查完立刻把结果连同来源一起存下来：

```bash
# 免签（已核验）
python3 $S/entry_check.py dest --destination Thailand --traveler Lin \
  --requirement visa_free --verified verified \
  --source "https://www.thaievisa.go.th/" --source-date 2026-10-20 \
  --arrival 2026-12-10 --departure 2026-12-20 --purpose tourism \
  --passport-validity-months 6 --blank-pages 1

# e-Visa（有申请窗口，要算 apply-by）
python3 $S/entry_check.py dest --destination Singapore --traveler Lin \
  --requirement evisa --verified verified \
  --source "https://www.ica.gov.sg/" --source-date 2026-10-25 \
  --arrival 2026-12-21 --departure 2026-12-24 \
  --passport-validity-months 6 --lead-days 3

# 必须办签证（准备期长）
python3 $S/entry_check.py dest --destination India --traveler Lin \
  --requirement visa_required --verified verified \
  --source "https://indianvisaonline.gov.in/" --source-date 2026-10-22 \
  --arrival 2026-12-25 --lead-days 30 \
  --passport-validity-months 6 --blank-pages 2 \
  --fee "INR 6,500"

# 转机国 —— 单独记一条
python3 $S/entry_check.py dest --destination Qatar --traveler Lin \
  --requirement eta --verified verified \
  --source "https://www.visqatar.qa/" --source-date 2026-10-26 \
  --arrival 2026-12-25 --purpose transit
```

**7 种 requirement class：**

| class | 含义 | severity | 典型准备期 |
|---|---|---|---|
| `visa_free` | 免签，凭有效护照入境 | ok | 0 |
| `eta` | 电子旅行授权（ETA/eTA），线上填，几分钟到 72 小时 | note | 1 天 |
| `evisa` | 电子签证，线上申请，不用跑使馆 | apply | 3 天 |
| `visa_on_arrival` | 落地签，抵达时现场办 | note | 0 |
| `visa_required` | 必须办签证（纸签/生物信息） | apply | 30 天 |
| `restricted` | 限制或禁止入境 | **blocker** | — |
| `unknown` | 官方来源尚未查 | **blocker** | — |

**3 种核验状态（只有 `verified` 能解除阻断）：**

| 状态 | 含义 |
|---|---|
| `verified` | 已对照第一方官方来源核实，并记录了来源与日期 |
| `likely` | 高度可能，但未对照官方来源确认 → **会报警告** |
| `unverified` | 没查 → **按没通过处理** |

**官方查证渠道（只用第一方，别用"签证代理"网站）：**

| 渠道 | 说明 |
|---|---|
| 目的地移民局 / 边检机构官网 | 第一方，首选 |
| 目的地驻你所在国的大使馆 / 领馆 | 第一方，明确列出你这类护照的要求 |
| 你国外交部的旅行建议 | 第一方，通常有一行明确的"签证要求" |
| IATA Travel Centre (Timatic) | https://www.iatatravelcentre.com/ —— 航司登机时用的就是它 |
| WHO / CDC 旅行健康 | https://www.who.int/travel-advice/ 、https://wwwnc.cdc.gov/travel/ —— 疫苗与健康入境规则 |
| 官方签证申请门户 | **只**用使馆官网指名的那个政府门户 |

> **不要凭"通常""一般来说"来填 `--verified verified`。** 记不准就填 `likely`，脚本会提醒你。这不是保守 —— 这是这个 skill 存在的理由。

### Step 3: 跑矩阵，把规则摊开看

```bash
python3 $S/entry_check.py matrix
```

```
====================================================================================================
DESTINATION: Thailand   2026-12-10 → 2026-12-20
  purpose: tourism
====================================================================================================
  Lin            Visa-free / no visa  [VERIFIED]
      source      : https://www.thaievisa.go.th/  (checked 2026-10-20)
      passport    : must be valid 6 months beyond arrival
      blank pages : 1 required
```

### Step 4: 算时间线 —— 申请窗口可能已经关了

```bash
python3 $S/entry_check.py timeline
```

```
destination            traveler       class              apply-by     lead    status
----------------------------------------------------------------------------------------------------
India                  Lin            visa_required      2026-11-25   30d     ok (25d left)
Singapore              Lin            evisa              2026-12-18   3d      ok (48d left)
Thailand               Lin            visa_free          —            —       no application window
```

- `⛔ late by Nd` —— 申请窗口已过，要么加急，要么改计划
- `⚠️ Nd left` —— 7 天内到期，今天就得动手
- `no application window` —— 不需要提前申请，**但规则本身仍需核验**

### Step 5: 只看真正会拦住你的事

```bash
python3 $S/entry_check.py blockers; echo "exit=$?"
```

```
sev      destination            traveler       detail
----------------------------------------------------------------------------------------------------
BLOCKER  India                  Lin            Passport expires 2027-04-20 — only 3 months valid beyond arrival, 6 required.
WARN     Qatar                  Lin            Visa-free / no visa is recorded but only 'unverified'. Confirm with the official source.
WARN     Singapore              Lin            e-Visa (electronic visa) is recorded but only 'likely'. Confirm with the official source.
BLOCKER  Singapore              Lin            Passport expires 2027-04-20 — only 3 months valid beyond arrival, 6 required.

3 blocker(s), 1 warning(s).
DO NOT BOOK until the blockers are resolved.
```

**脚本会检查这 7 类阻断条件：**

| 阻断条件 | 判定 | 为什么重要 |
|---|---|---|
| 目的地未记录任何规则 | BLOCKER | 没查 = 没通过 |
| `restricted` / `unknown` 类别 | BLOCKER | 限制入境或根本没核验 |
| 护照有效期 < 目的地要求 | BLOCKER | 6 个月规则是最常见的翻车点 |
| 空白页不足 | BLOCKER | 贴不下签证 / 盖不了章 |
| 疫苗 / 健康要求未满足 | BLOCKER | 黄热病证书等需提前生效 |
| 核验状态非 `verified` | WARN | 规则本身还没坐实 |
| 申请窗口已关闭 | WARN | 需要加急或改计划 |

**退出码 1 = 有硬阻断**，可以直接挂到 cron 或 CI 上做订票前的闸门。

### Step 6: 出预检档案

```bash
python3 $S/entry_check.py dossier --out ~/entry-preflight-2026-12.md
```

档案包含：旅客摘要 → 按目的地分组的规则矩阵（每条带来源与核验状态）→ 阻断项与警告 → apply-by 时间线 → **打印并随身带的清单**。

> 最后一节直接勾选：ETA/e-visa 的批准 PDF 存到本地了吗？签证贴纸在护照上吗？疫苗证书带了吗？

### Step 7（可选）：把护照期限接上 renewal-reminder

护照有效期、签证到期日应该和 `renewal-reminder` 联动 —— 这个 skill 关心的是「**这一趟**能不能成」，`renewal-reminder` 关心的是「**长期**会不会过期」。

```bash
# 把护照有效期登记到 renewal-reminder（6 个月旅行规则会自动生效）
hermes -s renewal-reminder
> "My passport expires 2027-04-20 — add it"
```

## Example Invocations

### 例 1：「12 月去泰国 + 新加坡，需要签证吗？」

**User:** `12 月去泰国玩 10 天，然后转新加坡回国，帮我查一下入境要求，我护照 2027 年 4 月到期`

**Agent:**

1. 先登记旅客并把护照有效期摆上桌面：
   ```bash
   python3 $S/entry_check.py traveler --name Lin --nationality CN \
     --passport-expiry 2027-04-20 --passport-blank-pages 2
   ```

2. 逐国查官方来源 —— **新加坡是转机国，不能因为"只是转机"就跳过**：
   ```bash
   python3 $S/entry_check.py dest --destination Thailand --traveler Lin \
     --requirement visa_free --verified verified \
     --source "https://www.thaievisa.go.th/" --source-date 2026-10-20 \
     --arrival 2026-12-10 --departure 2026-12-20 --purpose tourism \
     --passport-validity-months 6 --blank-pages 1

   python3 $S/entry_check.py dest --destination Singapore --traveler Lin \
     --requirement eta --verified verified \
     --source "https://www.ica.gov.sg/" --source-date 2026-10-25 \
     --arrival 2026-12-21 --departure 2026-12-24 --purpose transit
   ```

3. 跑阻断检测：
   ```bash
   python3 $S/entry_check.py blockers
   ```
   → `BLOCKER Thailand — Passport expires 2027-04-20 — only 4 months valid beyond arrival, 6 required.`

4. 报告结论：
   > **泰国和新加坡都免签/只需 ETA，签证本身不是问题。**
   > **但你的护照是个硬阻断。** 护照 2027-04-20 到期，12-10 入境时只剩 4 个月有效期，泰国要求 6 个月 —— 你会被拒绝登机。
   > 两个选择：
   > - **换护照**（提前 4–6 周办，多数国家新旧护照同期有效，只要旧护照带出入境章就能一起用）
   > - **改期**到 2027-05 之后
   >
   > 另外新加坡是转机国，我记的是 transit 用途 —— **如果你打算出机场逛一下**，规则可能不同（ETA 类别和过境免签不是一回事），这个我按 transit 查的，你要出关的话我再核一遍。

### 例 2：「下个月去印度，签证来得及吗？」

**User:** `我12月25号去印度出差待两周，签证来得及办吗？现在护照到2028年3月`

**Agent:**

1. 登记旅客与目的地，带上商务目的和停留时长：
   ```bash
   python3 $S/entry_check.py traveler --name Lin --nationality CN \
     --passport-expiry 2028-03-10 --passport-blank-pages 2
   ```

2. 查印度电子签门户：
   ```bash
   python3 $S/entry_check.py dest --destination India --traveler Lin \
     --requirement evisa --verified verified \
     --source "https://indianvisaonline.gov.in/" --source-date 2026-10-22 \
     --arrival 2026-12-25 --departure 2027-01-08 --purpose business \
     --lead-days 5 --passport-validity-months 6 --blank-pages 2 \
     --fee "INR 6,500" --max-stay "180 days"
   ```

3. 时间线：
   ```bash
   python3 $S/entry_check.py timeline
   ```
   → `India  Lin  evisa  2026-12-20  5d  ok (48d left)`

4. 阻断检测 → 护照有效期 15 个月远超 6 个月要求，**无阻断**。

5. 报告结论：
   > 护照没问题（15 个月有效期，远超 6 个月门槛）。电子签 5 个工作日，**最晚 12 月 20 日提交**，时间充裕。
   > 但要确认三件事：
   > - **商务签和旅游签是不同类别**，我按 business 查的，别拿旅游签去办公
   > - **两周 = 14 天**，在 180 天停留上限内，没问题
   > - 护照只剩 2 页空白页，够贴一张，但**以后办其他签证要留意**
   >
   > 建议：最晚 12 月 10 日提交，留出补材料的时间。

### 例 3：「明年全家去泰国，其中一个孩子还没办护照」

**User:** `明年3月全家去泰国，两个大人一个8岁小孩，小孩护照下个月才办下来`

**Agent:**

1. 三个旅客档案各建一个（**孩子的规则可能和大人不同**，不能套用）：
   ```bash
   for n in Dad Mom Kid; do
     python3 $S/entry_check.py traveler --name $n --nationality CN
   done
   python3 $S/entry_check.py traveler --name Kid --nationality CN \
     --passport-expiry 2027-09-01 --passport-blank-pages 2
   ```

2. 对泰国一次性登记三个旅客的规则：
   ```bash
   for n in Dad Mom Kid; do
     python3 $S/entry_check.py dest --destination Thailand --traveler $n \
       --requirement visa_free --verified verified \
       --source "https://www.thaievisa.go.th/" --source-date 2026-10-20 \
       --arrival 2027-03-05 --departure 2027-03-12 --purpose tourism \
       --passport-validity-months 6 --blank-pages 1
   done
   ```

3. 阻断检测 → 大人护照有效期够，**小孩护照 2027-09-01 到期，3 月入境时还有 6 个月整 —— 正好卡在门槛上**。

4. 报告结论：
   > 泰国免签，三人一致。**但小孩的护照要卡一下** —— 2027-09-01 到期，3 月 5 日入境时刚好满 6 个月，一天的误差都没有。
   > 建议：**要么孩子护照提前到 2027 年 9 月之后办**（下次续签时改），**要么把行程往后挪两个月**。
   > 另外孩子单独出行或与仅一方父母同行时，部分国家要求额外同意书/证明文件 —— 泰国免签这块通常不查，但带出去了还是建议带上出生证明原件。

## Common Pitfalls

| 问题 | 解决方案 |
|---|---|
| **凭 LLM 记忆直接回答"泰国免签"** | 绝不。必须查官方来源并把来源写进 `--source`。规则按**护照**分，不按国籍分 |
| **把"转机"当成"不用管"** | 转机国**单独记一条**。换航站楼、提取行李、隔夜转机都可能触发过境签 |
| **记不准却填了 `verified`** | 记不准填 `likely`，脚本会把它列为警告。宁可多一条警告，不要一次误机 |
| **只查了目的地，忘了查回程的过境国** | 每一条航线段的所有国家都要查一遍，包括返程 |
| **护照还有 7 个月有效期就放心了** | 多数国家要求**入境后**仍有 6 个月 —— 7 个月不够，要算**入境日**，不是今天 |
| **默认一个人一个规则** | 每个目的地 × 每个旅客各一条。孩子的要求、免签年限、残疾/公务护照都不同 |
| **以为"电子签 = 出发前不用管"** | ETA/e-visa **必须在出发前拿到**。`timeline` 里 apply-by 就是为此存在的 |
| **申请窗口已经关了才发现** | 先跑 `timeline` 再跑 `blockers`。来不及就加急或改计划，别硬闯 |
| **漏了健康/疫苗入境要求** | 黄热病等证书需提前 10 天以上生效。用 `--vaccine-required` 记录，脚本会核对旅客的接种史 |
| **把第三方的"签证代办网站"当权威** | 只用政府门户和使馆官网。代办站的信息经常过期且要加价 |
| **要求的长度写错（6 个月 vs 3 个月）** | 记录目的地**实际要求的月数**（`--passport-validity-months`），不要套用通用值 |
| **多国行程改了日期没同步** | `dest` 可重复执行覆盖记录 —— 改完日期重跑 `dest`，再跑一次 `timeline` |
| **以为一份档案可以多人共用** | 每个旅客一份档案（`--name` 区分），规则按人核对 |
| **把"停留天数超限"忘了检查** | `--max-stay` 记录上限，超了就可能被拒绝入境或罚款 |
| **带宠物/大量样品/特定药品但没申报** | 检疫与海关申报规则不在本 skill 范围 —— 单独查目的地海关官网并告知用户 |
| **文件只存在本机，出国前手机没电** | `dossier --out` 生成的文件存到**离线**位置，并打印一份纸质件 |

## Verification Checklist

**开始前**
- [ ] 每个旅客都有档案，且记录的是**护照国籍**（不是居住国/国籍）
- [ ] 每个旅客都记录了护照到期日、空白页数、已接种疫苗
- [ ] 已问清目的（旅游/商务/工作/留学/探亲）和停留时长

**查证中**
- [ ] **每一个**目的地都查过（含所有转机国，含返程经停国）
- [ ] 每条规则都有 `--source` 和 `--source-date`，来源是第一方（官方门户/使馆/移民局/IATA/WHO-CDC）
- [ ] 没有使用第三方"签证代理"网站作为来源
- [ ] 记不准的条目标了 `likely` 或 `unverified`，**没有**谎报 `verified`
- [ ] 记录了目的地要求的**护照有效期月数**（而非套用 6）
- [ ] 记录了空白页要求、停留上限、费用、准备期（有则记）

**出结论前**
- [ ] 跑过 `matrix` —— 人工扫一遍是否有漏记的国家
- [ ] 跑过 `timeline` —— 确认所有 apply-by 都没过期
- [ ] 跑过 `blockers` —— **BLOCKER 数量为 0**（或已明确告知用户后果）
- [ ] 疫苗/健康要求已与旅客接种史核对过
- [ ] 已把护照有效期登记进 `renewal-reminder`
- [ ] 输出的档案里每条规则都带着来源和核验状态

**交付时**
- [ ] 明确区分了「已核实的规则」和「需要你自己再确认的部分」
- [ ] 提醒用户：规则会变 —— 出发前 48 小时用同样方式复核一次
- [ ] ETA/e-visa 的批准文件已存到**离线**位置
- [ ] 阻断项不是"绕过去"而是"明确告知用户"

## Data Sources & Accuracy

**核验状态是这个 skill 的核心机制。** 每条记录都带一个状态，`verified` 才能解除阻断：

| 状态 | 判定标准 |
|---|---|
| `verified` | 已对照第一方官方来源（移民局 / 使馆 / 外交部 / IATA Timatic / WHO-CDC）核实，来源 URL 与查询日期已记录 |
| `likely` | 高度可能，但未对照官方来源确认 —— 会触发警告 |
| `unverified` | 未查证 —— 按未通过处理，触发警告 |

**第一方来源优先级：**
1. 目的地移民局 / 边检机构官网
2. 目的地驻你所在国的大使馆 / 领馆签证页
3. 你国外交部旅行建议（通常有一行明确的护照要求）
4. IATA Travel Centre (Timatic) —— 航司登机实际使用的判定库
5. WHO / CDC 旅行健康 —— 疫苗与健康入境规则
6. 官方签证申请门户（**仅限**使馆官网指名的那个）

**明确不在本 skill 范围内：**
- 移民法 / 居留延期 / 工作许可 —— 找当地移民局或持牌律师
- 海关申报、携带现金额度、危险品与受限物品 —— 查目的地海关官网
- 宠物检疫与进口许可 —— 查目的地农业/检疫部门
- 难民、庇护、遣返相关的特殊程序 —— 专业机构
- 过境免签与过境签的**细则差异** —— 部分国家按机场、是否入境、是否提取行李区分，需逐一核实官方说明

**准确性声明：**
- 本 skill **不做任何推断式回答**。它记录已核验的规则并做确定性运算（日期、期限、阻断判定）。规则本身来自你或 agent 查到的官方来源。
- 脚本内建的 `typical_lead_days`（ETA 1 天、e-visa 3 天、领馆签 30 天）只是**保守缺省值**，用于在未记录准备期时估算。它不是官方承诺 —— 一旦查到官方明确的准备期，用 `--lead-days` 覆盖。
- **签证规则随时会变。** 每次出行前 48 小时应重跑一次核验 —— 记录里的 `source_date` 就是给你看这个用的。
- 数据存在 `~/.hermes/entry-checker/trip.json`（权限 600）。包含护照号、到期日等敏感信息 —— 不上传、不外传。共享设备上用完请清理该文件。
- 脚本只读本地文件，**不发起任何网络请求**。联网查证由 agent 完成，`--source` 字段就是查证凭证。

---

**一句话总结**：这个 skill 不告诉你「泰国免签」—— 它告诉你「泰国免签这句话，是 2026-10-20 在 thaievisa.go.th 上查到的，你的护照在 12 月 10 日只剩 4 个月有效期，所以这一趟你走不了」。
