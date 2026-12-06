#!/usr/bin/env python3
"""
issue_tools.py — issue triage & authoring helpers for the `issue-triage-writer` skill.

Subcommands
-----------
  severity   Score a bug report on a 4-level severity rubric (S0..S3) with reasons.
  dedup      Detect duplicate/similar issues from titles + bodies (token Jaccard).
  title      Generate a Conventional-Commits-style issue title from a symptom.
  labels     Suggest labels from keywords + severity.
  body       Assemble a well-formed issue body from structured fields.
  needsinfo  Generate a needs-more-information comment asking targeted questions.
  lint       Lint a drafted issue body for missing reproduction / weak language.
  queue      Triage a JSON issue queue -> severity, labels, dup-of, action.

Everything is stdlib-only. Reads from files or stdin, writes to stdout.
Exit codes: 0 = ok, 1 = lint/validation failure, 2 = usage error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

# --------------------------------------------------------------------------
# Severity rubric
# --------------------------------------------------------------------------

SEVERITY_RUBRIC = {
    "S0": {
        "name": "Critical",
        "definition": "Data loss, security breach, or total outage affecting all users.",
        "sla": "Respond < 1h, fix < 24h",
        "tests": [
            (r"\b(data loss|corrupt(ed|ion)?|leak(ing|ed)?|breach|ransomware)\b", "mentions data loss / leak / breach"),
            (r"\b(all users|every( one)?|completely down|total outage|cannot log ?in at all)\b", "total outage for all users"),
            (r"\b(sql injection|xss|cve-\d{4}-\d+|privilege escalation|auth bypass)\b", "security vulnerability"),
        ],
    },
    "S1": {
        "name": "High",
        "definition": "Major feature broken or unusable for a common path, no viable workaround.",
        "sla": "Respond < 4h, fix < 3d",
        "tests": [
            (r"\b(crash(es|ed)?|segfault|panic|fatal)\b", "crash / panic"),
            (r"\b(all|every) (upload|export|import|login|checkout|payment)s?\b", "core path broken for everyone"),
            (r"\b(data (is )?wrong|incorrect|shows wrong|100%|always)\b", "produces wrong results"),
            (r"\b(cannot|can'?t|unable to|won'?t|fails? to) (export|import|upload|download|save|login|log in|check ?out|pay|sync|delete|invite|share)\b",
             "a named core action cannot complete"),
            (r"\b(empty (file|export|list)|zero byte|returns nothing|no data)\b", "action completes but produces an empty result"),
            (r"\b(500|502|503|internal server error)\b", "server error"),
            (r"\b(entirely|completely|totally) (broken|down|unusable)\b", "feature entirely unusable"),
        ],
    },
    "S2": {
        "name": "Medium",
        "definition": "Feature impaired, edge case, or a common path broken with a workaround.",
        "sla": "Respond < 1d, fix < 2w",
        "tests": [
            (r"\b(sometimes|intermittent(ly)?|occasionally|randomly)\b", "intermittent"),
            (r"\b(workaround|hack|manual (fix|tweak)|can ?t use but)\b", "has a workaround"),
            (r"\bon(ly)? (macos|windows|linux|iphone|android|safari|chrome)\b", "platform specific"),
            (r"\b(does ?n'?t persist|not persist|resets?|reverts?|lost after|disappears? after)\b",
             "state is lost / does not persist"),
            (r"\b(slow|laggy|lag|freeze|hang|timeout|delay(ed)?)\b", "degraded performance"),
            (r"\b(misalign|off.?center|overlap|cut off|truncat\w+|overflow)\b", "layout defect"),
            (r"\b(wrong (color|label|text|title|order|sort|filter))\b", "wrong value shown"),
            (r"\b(only (after|when|first|some))\b", "conditional / edge case only"),
            (r"\b(sometimes|not always|occasionally)\b", "conditional / edge case only"),
        ],
    },
    "S3": {
        "name": "Low",
        "definition": "Cosmetic, typo, minor annoyance, or nice-to-have improvement.",
        "sla": "Backlog",
        "tests": [
            (r"\b(typo|spelling|wording|label|capitaliz|cosmetic|styl(e|ing)|alignment)\b", "cosmetic"),
            (r"\b(nice to have|nit|minor|small thing|suggestion)\b", "nit / suggestion"),
        ],
    },
}

# Words that must never be used in a bug report title.
VAGUE_TITLE_PATTERNS = [
    (r"^it (doesn'?t|does not|won'?t|will not|can'?t|can not) work\.?$", "says only 'it doesn't work'"),
    (r"^broken$", "says only 'broken'"),
    (r"^bug$", "says only 'bug'"),
    (r"^issue$", "says only 'issue'"),
    (r"^help( me)?$", "says only 'help'"),
    (r"^not working$", "says only 'not working'"),
    (r"^error$", "says only 'error'"),
]

# Required sections in an issue body.
REQUIRED_SECTIONS = [
    ("Expected behavior", r"expected\s*(behavior)?|should\s|预期"),
    ("Actual behavior", r"actual\s*(behavior)?|instead|actually|实际"),
    ("Steps to reproduce", r"steps?\s*to\s*repro|repro(duction)?\s*steps?|步骤|复现"),
    ("Environment", r"environment|version|os|browser|node\.?js|环境"),
]

WEAK_PHRASES = [
    (r"\b(it|this|that) (doesn'?t|does not|won'?t|will not|can'?t|can not) work\b", "'it doesn't work' — say what actually happened"),
    (r"\bweird\b", "'weird' — describe the observed behavior"),
    (r"\bstrange\b", "'strange' — describe the observed behavior"),
    (r"\bbasically\b", "'basically' — remove filler"),
    (r"\bsomehow\b", "'somehow' — give the trigger"),
    (r"\bvery (slow|bad|badly)\b", "vague intensity — give a number"),
    (r"\bnot working properly\b", "'not working properly' — name the wrong result"),
    (r"\bfix pls\b", "'fix pls' — not actionable"),
    (r"\basap\b", "'asap' — severity comes from impact, not urgency"),
    (r"\bhelp me\b", "'help me' — not actionable"),
    (r"\bplease (fix|help|check)\b", "'please fix' — not actionable"),
]

REPRO_STEPS_MARKER = r"(^\s*\d+[.)]\s)|(^\s*[-*]\s+\d)|(步骤\s*\d)|(^\s*\d+\.\d)"

LABEL_RULES = [
    (r"\b(security|vuln|xss|csrf|injection|leak|expos)\w*\b", "security"),
    (r"\b(crash|panic|segfault)\b", "crash"),
    (r"\b(performance|slow|latency|timeout|timeout|hang|freeze)\w*\b", "performance"),
    (r"\b(ui|visual|layout|css|style|spacing|color)\b", "ui"),
    (r"\b(api|endpoint|backend|server|500|404|400)\b", "api"),
    (r"\b(mobile|ios|android|iphone|ipad)\b", "mobile"),
    (r"\b(docs?|documentation|typo)\b", "docs"),
    (r"\b(install|setup|onboard|config)\w*\b", "onboarding"),
    (r"\b(import|export|csv|xlsx|download)\w*\b", "data-io"),
    (r"\b(auth|login|signin|session|token|password|2fa)\w*\b", "auth"),
    (r"\b(i18n|translation|locale|language)\w*\b", "i18n"),
    (r"\b(db|database|postgres|mysql|sqlite|migration|index)\w*\b", "database"),
    (r"\b(test|flaky)\b", "testing"),
    (r"\b(feature request|would be nice|feature)\b", "enhancement"),
]

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "is", "are", "was", "were", "be", "been",
    "to", "of", "in", "on", "at", "for", "with", "it", "this", "that", "when",
    "i", "my", "we", "our", "you", "your", "he", "she", "they", "them", "there",
    "then", "so", "as", "by", "from", "not", "no", "if", "do", "does", "did",
    "have", "has", "had", "can", "could", "should", "would", "will", "can",
    "what", "which", "who", "how", "why", "where", "get", "got", "just", "like",
    "issue", "bug", "problem", "please", "thanks", "thank", "hi", "hello", "hey",
    "about", "also", "after", "before", "again", "still", "even", "some", "any",
    "very", "really", "thing", "things", "use", "using", "used", "one", "two",
    "app", "user", "users", "version", "repro", "step", "steps", "expected",
    "actual", "behavior", "behaviour", "work", "works", "working", "works",
}

TOKEN_RE = re.compile(r"[a-z0-9]+|[一-鿿]")


TOKEN_RE = re.compile(r"[a-z0-9]+|[一-鿿]")


def tokenize(text: str) -> list[str]:
    """Lowercase tokens minus stopwords. CJK is split per character."""
    toks = TOKEN_RE.findall((text or "").lower())
    return [t for t in toks if t not in STOPWORDS and len(t) > 1]


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    inter = len(a & b)
    return inter / len(a | b)


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------

def cmd_severity(args: argparse.Namespace) -> int:
    text = Path(args.text).read_text(encoding="utf-8") if args.text else sys.stdin.read()
    low = text.lower()

    hits: dict[str, list[str]] = {}
    for sev, meta in SEVERITY_RUBRIC.items():
        matched = [label for pat, label in meta["tests"] if re.search(pat, low, re.I)]
        if matched:
            hits[sev] = matched

    order = ["S0", "S1", "S2", "S3"]
    if args.force and args.force.upper() in SEVERITY_RUBRIC:
        chosen = args.force.upper()
        reason = "forced by --force"
    elif hits:
        chosen = next(s for s in order if s in hits)
        reason = "; ".join(hits[chosen])
    else:
        chosen = "S3"
        reason = "no severity signal found -> defaulting to Low"

    meta = SEVERITY_RUBRIC[chosen]
    print(f"severity : {chosen} ({meta['name']})")
    print(f"why      : {reason}")
    print(f"definition: {meta['definition']}")
    print(f"sla      : {meta['sla']}")
    if args.json:
        print(json.dumps({
            "severity": chosen,
            "name": meta["name"],
            "why": reason,
            "definition": meta["definition"],
            "sla": meta["sla"],
            "signals": hits,
        }, ensure_ascii=False, indent=2))
    return 0


def cmd_dedup(args: argparse.Namespace) -> int:
    """Compare one candidate against a list of existing issues.

    Existing issues come from a JSON array: [{"number":1,"title":"...","body":"..."}]
    or from a plain-text file with "number<TAB>title" per line.
    """
    existing = []
    if args.existing.endswith(".json"):
        existing = json.loads(Path(args.existing).read_text(encoding="utf-8"))
    else:
        for line in Path(args.existing).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            parts = line.split("\t", 1)
            if len(parts) == 2:
                existing.append({"number": parts[0], "title": parts[1]})

    cand_title = args.title or ""
    cand_body = Path(args.body).read_text(encoding="utf-8") if args.body else ""
    cand_tokens = set(tokenize(cand_title + " " + cand_body))

    scored = []
    for it in existing:
        t = set(tokenize(it.get("title", "") + " " + it.get("body", "")))
        score = jaccard(cand_tokens, t)
        scored.append((score, it))

    scored.sort(key=lambda x: x[0], reverse=True)
    threshold = args.threshold
    print(f"candidate tokens: {len(cand_tokens)}   existing issues: {len(existing)}   threshold: {threshold}")
    print("-" * 72)
    flagged = False
    for score, it in scored[: args.top]:
        mark = "DUP?" if score >= threshold else "ok  "
        if score >= threshold:
            flagged = True
        print(f"{mark} {score:.3f}  #{it.get('number','?')}  {it.get('title','')[:60]}")
    if not scored:
        print("(no existing issues to compare against)")
    if args.json:
        print(json.dumps({
            "duplicates": [
                {"number": it.get("number"), "title": it.get("title"), "score": round(s, 4)}
                for s, it in scored if s >= threshold
            ],
            "threshold": threshold,
        }, ensure_ascii=False, indent=2))
    return 2 if flagged and args.strict else 0


def cmd_title(args: argparse.Namespace) -> int:
    text = Path(args.text).read_text(encoding="utf-8") if args.text else sys.stdin.read()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    first = lines[0] if lines else ""

    # Drop a leading markdown heading / section label and use the first prose line.
    first = re.sub(r"^#+\s*", "", first)
    # Prefer the first line that is not a known section heading.
    for cand in lines:
        c = re.sub(r"^#+\s*", "", cand).strip()
        if c.lower() in {"summary", "expected behavior", "actual behavior",
                         "steps to reproduce", "environment", "additional context"}:
            continue
        first = c
        break
    first = re.sub(r"^\**\s*|\s*\**$", "", first).strip()

    scope = args.scope or ""
    body = f"{args.prefix}: {first}" if args.prefix else first
    title = f"{body}({scope})" if scope else body
    title = re.sub(r"\s+", " ", title).strip()

    problems = []
    # Lint the *subject* (without the scope suffix) so scope cannot mask a vague title.
    subject = first.lower().strip(" .!?")
    for pat, why in VAGUE_TITLE_PATTERNS:
        if re.match(pat, subject):
            problems.append(why)
    if len(title) > 72:
        problems.append(f"title is {len(title)} chars (>72) — GitHub truncates")
    if not re.search(r"[a-zA-Z一-鿿]", title):
        problems.append("title has no descriptive words")
    # Word count: CJK has no whitespace, so count characters instead of words.
    has_cjk = bool(re.search(r"[一-鿿]", subject))
    if has_cjk:
        n_words = len(re.findall(r"[一-鿿]|[a-z0-9]+", subject))
        too_short = n_words < 6
        unit = "char"
    else:
        n_words = len(subject.split())
        too_short = n_words <= 2
        unit = "word"
    if subject and too_short:
        problems.append(f"subject is only {n_words} {unit}(s) — say what and where")

    print(f"title : {title}")
    print(f"len   : {len(title)}")
    if problems:
        print("lint  : " + "; ".join(problems))
    else:
        print("lint  : clean")
    return 1 if problems and args.strict else 0


def cmd_labels(args: argparse.Namespace) -> int:
    text = Path(args.text).read_text(encoding="utf-8") if args.text else sys.stdin.read()
    low = text.lower()
    labels = []
    for pat, label in LABEL_RULES:
        if re.search(pat, low, re.I):
            labels.append(label)
    if args.severity:
        labels.append(f"severity/{args.severity.lower()}")
    if args.kind:
        labels.append(args.kind)
    labels = sorted(set(labels))
    print("labels: " + ", ".join(labels))
    return 0


def cmd_body(args: argparse.Namespace) -> int:
    fields = {
        "summary": args.summary,
        "expected": args.expected,
        "actual": args.actual,
        "steps": args.steps,
        "environment": args.environment,
        "context": args.context,
    }
    labels = {
        "summary": "## Summary",
        "expected": "## Expected behavior",
        "actual": "## Actual behavior",
        "steps": "## Steps to reproduce",
        "environment": "## Environment",
        "context": "## Additional context",
    }
    order = ["summary", "expected", "actual", "steps", "environment", "context"]
    out = []
    for k in order:
        if fields.get(k):
            val = fields[k]
            if k == "steps" and not re.search(REPRO_STEPS_MARKER, val, re.M):
                val = "\n".join(f"{i+1}. {s.strip()}" for i, s in enumerate(
                    [x for x in val.splitlines() if x.strip()]))
            out.append(f"{labels[k]}\n\n{val.strip()}\n")
    print("\n".join(out).rstrip() + "\n")
    return 0


def cmd_needsinfo(args: argparse.Namespace) -> int:
    """Ask targeted questions about what is missing, in the reporter's language."""
    text = Path(args.text).read_text(encoding="utf-8") if args.text else sys.stdin.read()
    low = text.lower()

    checks = [
        (r"(steps?\s*(to\s*)?(repro|reproduce|reproduction)|^steps?\s*[:：]|步骤|复现)", "steps_to_reproduce"),
        (r"(expected|should|预期|期望)", "expected"),
        (r"(actual|instead|actually|实际|现象)", "actual"),
        (r"(environment|version|os|browser|app version|环境|版本)", "environment"),
        (r"(error|traceback|stack ?trace|exception|报错|错误|异常)", "error_output"),
        (r"(workaround|hack|绕过)", "workaround"),
    ]
    missing = [name for pat, name in checks if not re.search(pat, low, re.I)]

    questions = {
        "steps_to_reproduce": "Could you post the exact steps to reproduce this from a clean state?",
        "expected": "What did you expect to happen instead?",
        "actual": "What actually happened? (Paste the exact error message or output.)",
        "environment": "Which environment did this happen in? (OS + app version + browser/device.)",
        "error_output": "Could you paste the full error message or stack trace, including any request IDs?",
        "workaround": "Is there any workaround you found? If so, what exactly did you do?",
    }
    cjk = bool(re.search(r"[一-鿿]", text))
    if cjk:
        questions = {
            "steps_to_reproduce": "能否提供从干净状态开始的完整复现步骤？",
            "expected": "你预期的结果是什么？",
            "actual": "实际发生了什么？（请贴出完整的报错信息。）",
            "environment": "这是在什么环境下出现的？（操作系统 + 版本 + 浏览器/设备。）",
            "error_output": "能否贴出完整的错误堆栈或请求 ID？",
            "workaround": "有没有找到临时绕过的方法？具体是怎么做的？",
        }

    print(f"missing : {len(missing)} item(s) -> {', '.join(missing) if missing else 'nothing missing'}")
    print("-" * 72)
    for m in missing:
        print(f"- {questions[m]}")
    if args.json:
        print(json.dumps({"missing": missing}, ensure_ascii=False, indent=2))
    return 0


def cmd_lint(args: argparse.Namespace) -> int:
    text = Path(args.text).read_text(encoding="utf-8") if args.text else sys.stdin.read()
    errors, warnings = [], []

    for label, pat in REQUIRED_SECTIONS:
        if not re.search(pat, text, re.I):
            errors.append(f"missing section: {label}")

    if not re.search(REPRO_STEPS_MARKER, text, re.M):
        errors.append("steps to reproduce are not numbered — hard to follow")

    for pat, msg in WEAK_PHRASES:
        for m in re.finditer(pat, text, re.I):
            errors.append(f"{msg}  (matched: {m.group(0)!r})")

    if re.search(r"\b(obviously|clearly|simply|just)\b", text, re.I):
        warnings.append("contains 'obviously/clearly/simply/just' — condescending to the reader")
    if len(text) < 200:
        warnings.append(f"body is short ({len(text)} chars) — likely missing detail")
    if len(text) > 8000:
        warnings.append(f"body is very long ({len(text)} chars) — consider moving logs into a gist/paste")
    if re.search(r"(api[_-]?key|secret|password|token)\s*[:=]\s*\S+", text, re.I):
        errors.append("possible credential leaked in the body — redact before posting")
    if not re.search(r"\b(1\.\d|2\.\d|v?\d+\.\d+)\b", text):
        warnings.append("no version number detected — add the affected version")

    print(f"errors  : {len(errors)}")
    for e in errors:
        print(f"  [E] {e}")
    print(f"warnings: {len(warnings)}")
    for w in warnings:
        print(f"  [W] {w}")
    return 1 if errors else 0


def cmd_queue(args: argparse.Namespace) -> int:
    issues = json.loads(Path(args.queue).read_text(encoding="utf-8"))
    results = []
    for it in issues:
        num = it.get("number")
        title = it.get("title", "")
        body = it.get("body", "")
        blob = f"{title}\n{body}"

        # severity
        low = blob.lower()
        sev = "S3"
        for s in ["S0", "S1", "S2", "S3"]:
            if any(re.search(p, low, re.I) for p, _ in SEVERITY_RUBRIC[s]["tests"]):
                sev = s
                break

        # labels
        labs = sorted({lab for pat, lab in LABEL_RULES if re.search(pat, low, re.I)})
        labs.append(f"severity/{sev.lower()}")

        # completeness
        missing = [name for pat, name in [
            (r"(steps?\s*(to\s*)?(repro|reproduce|reproduction)|步骤|复现|^steps?\s*[:：])", "repro"),
            (r"(expected|should|预期|期望)", "expected"),
            (r"(actual|instead|actually|实际|现象)", "actual"),
            (r"(environment|version|os|browser|app version|环境|版本)", "environment"),
        ] if not re.search(pat, low, re.I | re.M)]

        # duplicates within the queue
        tokens = set(tokenize(blob))
        dup_of = None
        for prev in results:
            score = jaccard(tokens, set(tokenize(prev["_tokens"])))
            if score >= args.threshold:
                dup_of = {"number": prev["number"], "score": round(score, 4)}
                break

        action = "needs-info" if missing else ("duplicate" if dup_of else "ready")

        results.append({
            "number": num,
            "title": title,
            "severity": sev,
            "labels": labs,
            "missing": missing,
            "dup_of": dup_of,
            "action": action,
            "_tokens": " ".join(tokens),
        })

    print(f"{'#':<8} {'SEV':<4} {'ACTION':<12} {'MISSING':<26} TITLE")
    print("-" * 100)
    for r in results:
        miss = ",".join(r["missing"]) or "-"
        dup = f" dup#{r['dup_of']['number']}" if r["dup_of"] else ""
        print(f"{r['number']:<8} {r['severity']:<4} {r['action']:<12} {miss:<26} {r['title'][:44]}{dup}")

    counts = Counter(r["action"] for r in results)
    print("-" * 100)
    print("summary: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    sev_counts = Counter(r["severity"] for r in results)
    print("severity: " + ", ".join(f"{k}={v}" for k, v in sorted(sev_counts.items())))

    if args.json:
        clean = [{k: v for k, v in r.items() if k != "_tokens"} for r in results]
        print(json.dumps(clean, ensure_ascii=False, indent=2))
    return 0


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="issue_tools.py", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("severity", help="score a report on the S0-S3 rubric")
    s.add_argument("--text", help="path to report text (default: stdin)")
    s.add_argument("--force", help="force a severity code (S0-S3)")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_severity)

    s = sub.add_parser("dedup", help="find duplicate issues")
    s.add_argument("--existing", required=True, help="JSON array or TSV file of existing issues")
    s.add_argument("--title", help="candidate title")
    s.add_argument("--body", help="candidate body file")
    s.add_argument("--threshold", type=float, default=0.45)
    s.add_argument("--top", type=int, default=10)
    s.add_argument("--strict", action="store_true", help="exit 2 if a duplicate is found")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_dedup)

    s = sub.add_parser("title", help="generate + lint an issue title")
    s.add_argument("--text", help="path to report text (default: stdin)")
    s.add_argument("--scope", help="optional scope, e.g. api")
    s.add_argument("--prefix", help="optional prefix, e.g. bug")
    s.add_argument("--strict", action="store_true")
    s.set_defaults(func=cmd_title)

    s = sub.add_parser("labels", help="suggest labels")
    s.add_argument("--text", help="path to report text (default: stdin)")
    s.add_argument("--severity", help="S0-S3")
    s.add_argument("--kind", help="bug|enhancement|docs|question")
    s.set_defaults(func=cmd_labels)

    s = sub.add_parser("body", help="assemble a well-formed issue body")
    s.add_argument("--summary")
    s.add_argument("--expected")
    s.add_argument("--actual")
    s.add_argument("--steps")
    s.add_argument("--environment")
    s.add_argument("--context")
    s.set_defaults(func=cmd_body)

    s = sub.add_parser("needsinfo", help="generate a needs-info comment")
    s.add_argument("--text", help="path to report text (default: stdin)")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_needsinfo)

    s = sub.add_parser("lint", help="lint a drafted issue body")
    s.add_argument("--text", help="path to issue body (default: stdin)")
    s.set_defaults(func=cmd_lint)

    s = sub.add_parser("queue", help="triage a JSON issue queue")
    s.add_argument("--queue", required=True, help="JSON array of {number,title,body}")
    s.add_argument("--threshold", type=float, default=0.5)
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_queue)

    return p


def main(argv: list[str]) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except FileNotFoundError as e:
        print(f"error: file not found: {e.filename}", file=sys.stderr)
        return 2
    except BrokenPipeError:
        return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
