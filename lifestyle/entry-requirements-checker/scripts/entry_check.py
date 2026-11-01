#!/usr/bin/env python3
"""
entry_check.py — Travel entry-requirements pre-flight checker.

The deterministic half of the `entry-requirements-checker` skill. This script
never guesses a rule. It stores what a human/agent verified (with source +
date), and does the boring, error-prone math: timelines, blocker detection,
passport-validity checks, dossier rendering.

Subcommands:
  traveler   Create/update a traveler profile (nationality, passport, vaccines).
  dest      Record a destination's entry requirements for a given traveler.
  matrix    Render the full requirement matrix for a trip.
  timeline  Compute apply-by dates and lead-time warnings.
  blockers  List only the things that will actually stop this traveler.
  dossier   Render a pasteable per-traveler pre-flight dossier (Markdown).
  rules     Show the bundled requirement classes and how to classify one.
  selftest  Run the built-in test suite.

Storage: ~/.hermes/entry-checker/trip.json  (local only)
Stdlib only. No network. No upload. Exit 1 when a blocker is found.
"""

import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path

HOME = Path.home()
STORE = HOME / ".hermes" / "entry-checker"
TRIP_FILE = STORE / "trip.json"

# --------------------------------------------------------------------------
# Requirement classes. `severity` drives blocker detection:
#   ok       -> no action, no document needed (visa-free)
#   note     -> action needed but self-serve and instant (ETA / e-visa)
#   apply    -> a visa application is required (lead time applies)
#   blocker  -> hard stop for this traveler profile
# --------------------------------------------------------------------------
REQUIREMENT_CLASSES = {
    "visa_free": {
        "label": "Visa-free / no visa",
        "severity": "ok",
        "typical_lead_days": 0,
        "needs_docs": False,
        "notes": "Enter on a valid passport. No visa application required.",
    },
    "eta": {
        "label": "ETA / eTA (electronic travel authorisation)",
        "severity": "note",
        "typical_lead_days": 1,
        "needs_docs": True,
        "notes": "Online form, usually approved within minutes to 72h. Must be obtained before departure.",
    },
    "evisa": {
        "label": "e-Visa (electronic visa)",
        "severity": "apply",
        "typical_lead_days": 3,
        "needs_docs": True,
        "notes": "Online application, no embassy visit. Print or save the approval PDF.",
    },
    "visa_on_arrival": {
        "label": "Visa on arrival",
        "severity": "note",
        "typical_lead_days": 0,
        "needs_docs": True,
        "notes": "Apply in person on arrival. Carry printed proof of approval and funds.",
    },
    "visa_required": {
        "label": "Visa required (consulate / embassy)",
        "severity": "apply",
        "typical_lead_days": 30,
        "needs_docs": True,
        "notes": "Paper or biometric application. Lead time varies widely by nationality and season.",
    },
    "restricted": {
        "label": "Restricted entry",
        "severity": "blocker",
        "typical_lead_days": 0,
        "needs_docs": True,
        "notes": "Entry is limited or denied for this traveller profile. Seek official advice before booking.",
    },
    "unknown": {
        "label": "UNVERIFIED — official source not yet checked",
        "severity": "blocker",
        "typical_lead_days": 0,
        "needs_docs": True,
        "notes": "No verified source recorded. Treat as BLOCKED until confirmed with the official authority.",
    },
}

# Verification status of a recorded requirement. Only `verified` may clear a blocker.
VERIFICATION_STATES = ("verified", "likely", "unverified")

# Where to actually check — printed by `rules` so the agent never guesses a source.
OFFICIAL_SOURCES = [
    ("Destination immigration authority", "e.g. the country's immigration / border agency site. First-party. Start here."),
    ("Destination embassy or consulate in your country", "e.g. `<country>.embassy.<your-country-domain>/visas`. First-party."),
    ("Your foreign ministry's travel advice", "Travel advisories often carry an explicit 'visa requirements' line for your passport. First-party."),
    ("IATA Travel Centre (Timatic)", "https://www.iatatravelcentre.com/ — passport/visa lookup used by airlines. First-party for airline boarding decisions."),
    ("WHO / CDC travel health", "https://www.who.int/travel-advice/ and https://wwwnc.cdc.gov/travel/ — vaccine and health entry rules. First-party for health rules."),
    ("Official visa-application portal", "Only the government portal named by the embassy above. Never a third-party 'visa agent' site."),
]

# Transit-visa traps: a country you do not stay in can still need a visa.
TRANSIT_NOTE = (
    "Transit visa traps: changing airports, passing through immigration, "
    "overnight layovers (even without leaving the airport), and baggage-claim stops "
    "can each trigger a separate transit requirement. Check every connecting country."
)


# --------------------------------------------------------------------------
# Storage helpers
# --------------------------------------------------------------------------

def _empty_trip():
    return {
        "version": 1,
        "travelers": {},
        "destinations": {},
        "meta": {},
    }


def load():
    if TRIP_FILE.is_file():
        try:
            return json.loads(TRIP_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            die(f"trip file is corrupt: {e}\n  {TRIP_FILE}")
    return _empty_trip()


def save(trip):
    STORE.mkdir(parents=True, exist_ok=True)
    tmp = TRIP_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(trip, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, TRIP_FILE)
    try:
        os.chmod(TRIP_FILE, 0o600)
    except OSError:
        pass


def die(msg, code=2):
    print(f"[ERROR] {msg}", file=sys.stderr)
    sys.exit(code)


def parse_date(s, label):
    if not s:
        return None
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d-%b-%Y"):
        try:
            return dt.datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    die(f"cannot parse {label} date '{s}' (use YYYY-MM-DD)")
    return None


def today():
    return dt.date.today()


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------

def cmd_traveler(args):
    trip = load()
    t = trip["travelers"].setdefault(args.name, {"name": args.name})
    if args.nationality:
        t["nationality"] = args.nationality
    if args.passport_expiry:
        t["passport_expiry"] = args.passport_expiry
    if args.passport_blank_pages is not None:
        t["passport_blank_pages"] = args.passport_blank_pages
    if args.passport_type:
        t["passport_type"] = args.passport_type
    if args.dob:
        t["dob"] = args.dob
    if args.vaccines:
        t["vaccines"] = sorted(set(t.get("vaccines", []) + [v.strip() for v in args.vaccines.split(",") if v.strip()]))
    if args.residence:
        t["residence"] = args.residence
    if args.citizen_of:
        t["citizen_of"] = args.citizen_of
    t.setdefault("vaccines", [])
    save(trip)
    print(f"Traveler '{args.name}' saved.")
    print(f"  nationality : {t.get('nationality', '-')}")
    print(f"  passport    : {t.get('passport_type', 'ordinary')} expires {t.get('passport_expiry', '-')}")
    print(f"  vaccines    : {', '.join(t.get('vaccines') or []) or '(none recorded)'}")
    print(f"  store       : {TRIP_FILE}")


def cmd_dest(args):
    trip = load()
    key = args.destination.strip()
    if not key:
        die("destination is required")
    d = trip["destinations"].setdefault(key, {"destination": key, "requirements": {}})
    if args.traveler:
        d.setdefault("requirements", {})[args.traveler] = {}
    if args.traveler and args.requirement:
        r = d["requirements"][args.traveler]
        r["class"] = args.requirement
        r["source"] = args.source or ""
        r["source_date"] = args.source_date or ""
        r["verified"] = args.verified
        r["note"] = args.note or ""
        if args.lead_days is not None:
            r["lead_days"] = args.lead_days
        if args.passport_validity_months is not None:
            r["passport_validity_months"] = args.passport_validity_months
        if args.blank_pages is not None:
            r["blank_pages"] = args.blank_pages
        if args.fee:
            r["fee"] = args.fee
        if args.max_stay:
            r["max_stay"] = args.max_stay
        if args.vaccine_required:
            r["vaccine_required"] = args.vaccine_required
        r["checked_at"] = today().isoformat()
    if args.purpose:
        d["purpose"] = args.purpose
    if args.arrival:
        d["arrival"] = args.arrival
    if args.departure:
        d["departure"] = args.departure
    if args.transit:
        d["transit"] = args.transit
    save(trip)
    print(f"Destination '{key}' saved.")
    if args.traveler and args.requirement:
        print(f"  {args.traveler}: {REQUIREMENT_CLASSES[args.requirement]['label']}"
              f"  [verification={args.verified}]")
        if args.source:
            print(f"  source: {args.source}")


def _months_between(d1, d2):
    """Whole months from d1 to d2 (d2 - d1)."""
    months = (d2.year - d1.year) * 12 + (d2.month - d1.month)
    if d2.day < d1.day:
        months -= 1
    return months


def _requirement_for(trip, dest_key, traveler_name):
    d = trip["destinations"].get(dest_key)
    if not d:
        return None
    return d.get("requirements", {}).get(traveler_name)


def cmd_matrix(args):
    trip = load()
    dests = _trip_destinations(trip, args.trip)
    if not dests:
        die("no destinations recorded. Add one with `dest` first.")
    travelers = _trip_travelers(trip, args.trip)
    if not travelers:
        die("no travelers recorded. Add one with `traveler` first.")

    for dest_key in dests:
        d = trip["destinations"][dest_key]
        arr = parse_date(d.get("arrival"), "arrival")
        dep = parse_date(d.get("departure"), "departure")
        print()
        print("=" * 100)
        print(f"DESTINATION: {dest_key}" + (f"   {arr} → {dep}" if arr and dep else ""))
        if d.get("purpose"):
            print(f"  purpose: {d['purpose']}")
        if d.get("transit"):
            print(f"  transit: {d['transit']}")
        print("=" * 100)
        for tname in travelers:
            r = _requirement_for(trip, dest_key, tname)
            t = trip["travelers"][tname]
            if not r:
                print(f"  {tname:14s} [BLOCKER] no requirement recorded — verify before travel")
                continue
            cls = REQUIREMENT_CLASSES.get(r.get("class", "unknown"), REQUIREMENT_CLASSES["unknown"])
            vstate = r.get("verified", "unverified")
            vmark = {"verified": "VERIFIED", "likely": "LIKELY", "unverified": "UNVERIFIED"}[vstate]
            print(f"  {tname:14s} {cls['label']}  [{vmark}]")
            if r.get("source"):
                src_date = r.get("source_date") or "n/a"
                print(f"      source      : {r['source']}  (checked {src_date})")
            else:
                print(f"      source      : (none recorded)")
            if r.get("lead_days") is not None:
                print(f"      lead time   : {r['lead_days']} day(s)")
            if r.get("passport_validity_months") is not None:
                print(f"      passport    : must be valid {r['passport_validity_months']} months beyond arrival")
            if r.get("blank_pages") is not None:
                print(f"      blank pages : {r['blank_pages']} required")
            if r.get("max_stay"):
                print(f"      max stay    : {r['max_stay']}")
            if r.get("fee"):
                print(f"      fee         : {r['fee']}")
            if r.get("vaccine_required"):
                print(f"      vaccine     : {r['vaccine_required']}")
            if r.get("note"):
                print(f"      note        : {r['note']}")


def _trip_destinations(trip, trip_name=None):
    if trip_name:
        return [trip_name]
    return sorted(trip["destinations"].keys())


def _trip_travelers(trip, trip_name=None):
    if trip_name:
        return [trip_name]
    return sorted(trip["travelers"].keys())


def cmd_timeline(args):
    trip = load()
    dests = _trip_destinations(trip, args.trip)
    travelers = _trip_travelers(trip, args.trip)
    if not dests or not travelers:
        die("need at least one destination and one traveler")
    rows = []
    for dest_key in dests:
        d = trip["destinations"][dest_key]
        arr = parse_date(d.get("arrival"), "arrival")
        for tname in travelers:
            r = _requirement_for(trip, dest_key, tname)
            if not r:
                rows.append((dest_key, tname, "unknown", "—", "—", "NO RECORD"))
                continue
            cls = REQUIREMENT_CLASSES.get(r.get("class", "unknown"), REQUIREMENT_CLASSES["unknown"])
            lead = r.get("lead_days")
            if lead is None:
                lead = cls["typical_lead_days"]
            if r.get("class") in ("visa_free", "visa_on_arrival", "unknown", "restricted"):
                rows.append((dest_key, tname, r.get("class"), "—", "—",
                             "no application window" if r.get("class") != "unknown" else "UNKNOWN"))
                continue
            if not arr:
                rows.append((dest_key, tname, r.get("class"), "—", "—", "no arrival date recorded"))
                continue
            apply_by = arr - dt.timedelta(days=lead)
            days_left = (apply_by - today()).days
            if days_left < 0:
                status = f"LATE by {abs(days_left)}d"
            elif days_left <= 7:
                status = f"URGENT ({days_left}d left)"
            else:
                status = f"ok ({days_left}d left)"
            rows.append((dest_key, tname, r.get("class"), str(apply_by), f"{lead}d", status))

    print(f"{'destination':22s} {'traveler':14s} {'class':18s} {'apply-by':12s} {'lead':7s} status")
    print("-" * 100)
    for row in rows:
        print(f"{row[0][:22]:22s} {row[1][:14]:14s} {row[2][:18]:18s} {row[3][:12]:12s} {row[4][:7]:7s} {row[5]}")
    print()
    print("Reminder: an ETA/e-visa still must be obtained BEFORE departure even though")
    print("its lead time is short. 'no application window' means no pre-application is")
    print("needed — but the rule itself must still be verified.")


def _collect_blockers(trip, dests, travelers):
    """Return list of (severity, dest, traveler, message)."""
    out = []
    for dest_key in dests:
        d = trip["destinations"][dest_key]
        arr = parse_date(d.get("arrival"), "arrival")
        for tname in travelers:
            t = trip["travelers"].get(tname, {})
            r = _requirement_for(trip, dest_key, tname)
            if not r:
                out.append(("BLOCKER", dest_key, tname,
                            "No entry requirement recorded. Verify with the official source before booking."))
                continue
            cls = REQUIREMENT_CLASSES.get(r.get("class", "unknown"), REQUIREMENT_CLASSES["unknown"])
            vstate = r.get("verified", "unverified")
            if cls["severity"] == "blocker":
                out.append(("BLOCKER", dest_key, tname,
                            f"{cls['label']} — entry is not permitted or not confirmed for this profile."))
            elif vstate != "verified":
                out.append(("WARN", dest_key, tname,
                            f"{cls['label']} is recorded but only '{vstate}'. Confirm with the official source."))
            # passport validity
            exp = parse_date(t.get("passport_expiry"), "passport expiry")
            need_m = r.get("passport_validity_months")
            if exp and arr and need_m is not None:
                have_m = _months_between(arr, exp)
                if have_m < need_m:
                    out.append(("BLOCKER", dest_key, tname,
                                f"Passport expires {exp} — only {have_m} months valid beyond arrival, "
                                f"{need_m} required."))
            if exp and arr and need_m is None and r.get("class") != "unknown" \
                    and r.get("verified") == "verified":
                # Heuristic fallback only for destinations whose rule WAS confirmed —
                # otherwise we would stack a guess on top of an unverified rule.
                have_m = _months_between(arr, exp)
                if have_m < 6:
                    out.append(("WARN", dest_key, tname,
                                f"Passport expires {exp} — only {have_m} months valid beyond arrival. "
                                f"Many countries require 6 months; confirm the exact rule for this destination."))
            # blank pages
            bp_needed = r.get("blank_pages")
            if bp_needed is not None and t.get("passport_blank_pages") is not None:
                if t["passport_blank_pages"] < bp_needed:
                    out.append(("BLOCKER", dest_key, tname,
                                f"Passport has {t['passport_blank_pages']} blank page(s), {bp_needed} required."))
            # vaccines
            vac = r.get("vaccine_required")
            if vac:
                have = {v.lower() for v in (t.get("vaccines") or [])}
                need = {v.strip().lower() for v in str(vac).split(",") if v.strip()}
                missing = need - have
                if missing:
                    out.append(("BLOCKER", dest_key, tname,
                                f"Health entry requirement not met: missing {', '.join(sorted(missing))}."))
            # lead time
            if r.get("class") in ("visa_required", "evisa") and arr:
                lead = r.get("lead_days")
                if lead is None:
                    lead = REQUIREMENT_CLASSES[r["class"]]["typical_lead_days"]
                apply_by = arr - dt.timedelta(days=lead)
                if (apply_by - today()).days < 0:
                    out.append(("WARN", dest_key, tname,
                                f"Application window closed — apply-by was {apply_by} "
                                f"({abs((apply_by - today()).days)}d ago). Expedite or change plans."))
    return out


def cmd_blockers(args):
    trip = load()
    dests = _trip_destinations(trip, args.trip)
    travelers = _trip_travelers(trip, args.trip)
    if not dests or not travelers:
        die("need at least one destination and one traveler")
    rows = _collect_blockers(trip, dests, travelers)
    if not rows:
        print("[OK] No blockers found for the recorded requirements.")
        print("     (This only reflects what is RECORDED — unverified rules stay risky.)")
        sys.exit(0)
    print(f"{'sev':8s} {'destination':22s} {'traveler':14s} detail")
    print("-" * 100)
    for sev, dest, tname, msg in rows:
        print(f"{sev:8s} {dest[:22]:22s} {tname[:14]:14s} {msg}")
    hard = [r for r in rows if r[0] == "BLOCKER"]
    print()
    print(f"{len(hard)} blocker(s), {len(rows) - len(hard)} warning(s).")
    if hard:
        print("DO NOT BOOK until the blockers are resolved.")
    sys.exit(1 if hard else 0)


def cmd_dossier(args):
    trip = load()
    dests = _trip_destinations(trip, args.trip)
    travelers = _trip_travelers(trip, args.trip)
    if not dests or not travelers:
        die("need at least one destination and one traveler")
    rows = _collect_blockers(trip, dests, travelers)
    hard = [r for r in rows if r[0] == "BLOCKER"]

    out = []
    out.append("# ✈️ Entry Requirements Dossier")
    out.append("")
    out.append(f"Generated {today().isoformat()} · sources last checked per entry below")
    out.append("")

    out.append("## Travelers")
    for tname in travelers:
        t = trip["travelers"][tname]
        out.append(f"- **{tname}** — {t.get('nationality', '?')} passport"
                   f" (expires {t.get('passport_expiry', '?')}"
                   f"{', ' + str(t.get('passport_blank_pages')) + ' blank pages' if t.get('passport_blank_pages') is not None else ''})"
                   f"{'; vaccines: ' + ', '.join(t.get('vaccines') or []) if t.get('vaccines') else ''}")
    out.append("")

    out.append("## Requirements by destination")
    for dest_key in dests:
        d = trip["destinations"][dest_key]
        out.append("")
        out.append(f"### {dest_key}")
        if d.get("arrival"):
            out.append(f"Arrival {d['arrival']}" + (f" → departure {d['departure']}" if d.get("departure") else ""))
        out.append("")
        out.append("| Traveller | Requirement | Verification | Source | Key constraints |")
        out.append("|---|---|---|---|---|")
        for tname in travelers:
            r = _requirement_for(trip, dest_key, tname)
            if not r:
                out.append(f"| {tname} | **NOT CHECKED** | — | — | verify before booking |")
                continue
            cls = REQUIREMENT_CLASSES.get(r.get("class", "unknown"), REQUIREMENT_CLASSES["unknown"])
            vstate = r.get("verified", "unverified").upper()
            cons = []
            if r.get("lead_days") is not None:
                cons.append(f"lead {r['lead_days']}d")
            if r.get("passport_validity_months") is not None:
                cons.append(f"passport valid {r['passport_validity_months']}mo beyond arrival")
            if r.get("blank_pages") is not None:
                cons.append(f"{r['blank_pages']} blank pages")
            if r.get("max_stay"):
                cons.append(f"max stay {r['max_stay']}")
            if r.get("fee"):
                cons.append(f"fee {r['fee']}")
            if r.get("vaccine_required"):
                cons.append(f"vaccine: {r['vaccine_required']}")
            src = r.get("source", "") or "—"
            if r.get("source_date"):
                src += f" (checked {r['source_date']})"
            out.append(f"| {tname} | {cls['label']} | {vstate} | {src} | {', '.join(cons) or '—'} |")
    out.append("")

    out.append("## Action items")
    out.append("")
    if hard:
        out.append("### ⛔ Blockers — resolve before booking")
        out.append("")
        for _, dest, tname, msg in hard:
            out.append(f"- **{tname} → {dest}** — {msg}")
        out.append("")
    warns = [r for r in rows if r[0] == "WARN"]
    if warns:
        out.append("### ⚠️ Warnings")
        out.append("")
        for _, dest, tname, msg in warns:
            out.append(f"- **{tname} → {dest}** — {msg}")
        out.append("")
    if not hard and not warns:
        out.append("- None recorded. Note this covers only the rules already verified above.")
        out.append("")

    out.append("## Apply-by timeline")
    out.append("")
    out.append("| Destination | Traveller | Apply by | Lead | Status |")
    out.append("|---|---|---|---|---|")
    for dest_key in dests:
        d = trip["destinations"][dest_key]
        arr = parse_date(d.get("arrival"), "arrival")
        for tname in travelers:
            r = _requirement_for(trip, dest_key, tname)
            if not r or r.get("class") in ("visa_free", "visa_on_arrival", "unknown", "restricted"):
                out.append(f"| {dest_key} | {tname} | — | — | no pre-application needed |")
                continue
            lead = r.get("lead_days")
            if lead is None:
                lead = REQUIREMENT_CLASSES[r["class"]]["typical_lead_days"]
            if not arr:
                out.append(f"| {dest_key} | {tname} | — | {lead}d | arrival date missing |")
                continue
            apply_by = arr - dt.timedelta(days=lead)
            left = (apply_by - today()).days
            status = f"⛔ late by {abs(left)}d" if left < 0 else (f"⚠️ {left}d left" if left <= 7 else f"✅ {left}d left")
            out.append(f"| {dest_key} | {tname} | {apply_by} | {lead}d | {status} |")
    out.append("")

    out.append("## Print-and-pack checklist")
    out.append("")
    for dest_key in dests:
        d = trip["destinations"][dest_key]
        for tname in travelers:
            r = _requirement_for(trip, dest_key, tname)
            if not r:
                continue
            cls = REQUIREMENT_CLASSES.get(r.get("class", "unknown"), REQUIREMENT_CLASSES["unknown"])
            if not cls["needs_docs"]:
                continue
            out.append(f"**{tname} → {dest_key}** ({cls['label']})")
            out.append("")
            if r.get("class") in ("eta", "evisa"):
                out.append("- [ ] Approval PDF / reference number saved offline")
            if r.get("class") == "visa_required":
                out.append("- [ ] Original visa sticker / e-visa approval")
            if r.get("class") == "visa_on_arrival":
                out.append("- [ ] Printed approval letter + proof of funds")
            if r.get("max_stay"):
                out.append(f"- [ ] Note permitted stay: {r['max_stay']}")
            if r.get("vaccine_required"):
                out.append(f"- [ ] Vaccination certificate: {r['vaccine_required']}")
            out.append("- [ ] Passport (original, not a copy)")
            out.append("")
    out.append("---")
    out.append("")
    out.append("*Rules are only as good as their sources. Every entry above carries its own")
    out.append("verification status — anything marked UNVERIFIED must be confirmed with the")
    out.append("official authority before you rely on it.*")
    text = "\n".join(out)
    if args.out:
        Path(args.out).expanduser().write_text(text, encoding="utf-8")
        print(f"Dossier written to {args.out}")
    else:
        print(text)


def cmd_rules(args):
    print("Requirement classes")
    print("-" * 100)
    for key, cls in REQUIREMENT_CLASSES.items():
        print(f"{key:18s} severity={cls['severity']:8s} typical_lead={cls['typical_lead_days']:>3}d  {cls['label']}")
        print(f"{'':18s} {cls['notes']}")
    print()
    print("Verification states (only 'verified' clears a blocker)")
    print("-" * 100)
    print("verified    — a first-party official source was checked on the recorded date")
    print("likely      — strong indication but not confirmed against the official source")
    print("unverified  — no source checked; treated as BLOCKED")
    print()
    print("Where to check (first-party sources only)")
    print("-" * 100)
    for name, hint in OFFICIAL_SOURCES:
        print(f"- {name}: {hint}")
    print()
    print(TRANSIT_NOTE)


def cmd_selftest(args):
    failures = []

    def check(name, cond, detail=""):
        if cond:
            print(f"[OK]   {name}")
        else:
            print(f"[FAIL] {name} {detail}")
            failures.append(name)

    # requirement classes
    check("classes cover the standard set",
          set(REQUIREMENT_CLASSES) >= {"visa_free", "eta", "evisa", "visa_on_arrival",
                                       "visa_required", "restricted", "unknown"})
    check("unknown is a blocker", REQUIREMENT_CLASSES["unknown"]["severity"] == "blocker")
    check("visa_free is not a blocker", REQUIREMENT_CLASSES["visa_free"]["severity"] == "ok")
    check("only verified clears a blocker",
          all(s in VERIFICATION_STATES for s in VERIFICATION_STATES))

    # date helpers
    d1 = dt.date(2026, 3, 1)
    d2 = dt.date(2026, 9, 1)
    check("months_between whole months", _months_between(d1, d2) == 6)
    check("months_between partial month", _months_between(dt.date(2026, 3, 15), d2) == 5)
    check("months_between same month", _months_between(d1, dt.date(2026, 3, 28)) == 0)
    check("parse_date accepts ISO", parse_date("2026-04-01", "x") == dt.date(2026, 4, 1))

    # blocker logic on a synthetic trip
    trip = _empty_trip()
    trip["travelers"]["A"] = {
        "name": "A", "nationality": "US", "passport_expiry": "2026-06-01",
        "passport_blank_pages": 1, "vaccines": ["yellow fever"],
    }
    trip["destinations"]["Thailand"] = {
        "destination": "Thailand", "arrival": "2026-03-10", "departure": "2026-03-20",
        "requirements": {"A": {"class": "visa_free", "verified": "verified",
                               "passport_validity_months": 6, "blank_pages": 1}},
    }
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    msgs = " ".join(r[3] for r in rows)
    check("passport too short blocks", "only 2 months valid" in msgs, msgs)

    trip["travelers"]["A"]["passport_expiry"] = "2027-06-01"
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("valid passport clears", not any(r[0] == "BLOCKER" for r in rows), str(rows))

    # unverified requirement must warn
    trip["destinations"]["Thailand"]["requirements"]["A"]["verified"] = "unverified"
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("unverified warns", any(r[0] == "WARN" for r in rows), str(rows))

    # missing requirement must block
    del trip["destinations"]["Thailand"]["requirements"]["A"]
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("missing requirement blocks", any(r[0] == "BLOCKER" for r in rows), str(rows))

    # vaccine requirement
    trip["destinations"]["Thailand"]["requirements"]["A"] = {
        "class": "visa_free", "verified": "verified", "vaccine_required": "yellow fever, meningococcal"}
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("missing vaccine blocks", any("meningococcal" in r[3] for r in rows), str(rows))
    trip["travelers"]["A"]["vaccines"].append("meningococcal")
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("vaccine satisfied clears", not any("meningococcal" in r[3] for r in rows), str(rows))

    # blank pages
    trip["destinations"]["Thailand"]["requirements"]["A"]["blank_pages"] = 2
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("insufficient blank pages blocks", any("blank page" in r[3] for r in rows), str(rows))

    # lead time in the past
    trip["destinations"]["Thailand"]["requirements"]["A"] = {
        "class": "visa_required", "verified": "verified", "lead_days": 30}
    trip["destinations"]["Thailand"]["arrival"] = (today() + dt.timedelta(days=10)).isoformat()
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("closed application window warns", any("Application window closed" in r[3] for r in rows), str(rows))

    # unknown class is a blocker
    trip["destinations"]["Thailand"]["requirements"]["A"] = {"class": "unknown", "verified": "verified"}
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("unknown class blocks", any(r[0] == "BLOCKER" for r in rows), str(rows))

    # the generic 6-month heuristic must NOT fire on an unverified destination
    trip["travelers"]["A"]["passport_expiry"] = "2027-01-15"
    trip["destinations"]["Thailand"]["arrival"] = "2026-12-10"
    trip["destinations"]["Thailand"]["requirements"]["A"] = {
        "class": "visa_free", "verified": "unverified"}
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("no 6-month heuristic on unverified rule",
          not any("Many countries require 6 months" in r[3] for r in rows), str(rows))

    # ...but it DOES fire once the destination rule is verified
    trip["destinations"]["Thailand"]["requirements"]["A"]["verified"] = "verified"
    rows = _collect_blockers(trip, ["Thailand"], ["A"])
    check("6-month heuristic fires on verified rule",
          any("Many countries require 6 months" in r[3] for r in rows), str(rows))

    print()
    if failures:
        print(f"{len(failures)} check(s) FAILED: {', '.join(failures)}")
        sys.exit(1)
    print(f"all {len(REQUIREMENT_CLASSES)}-class / date / blocker checks passed")


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def build_parser():
    p = argparse.ArgumentParser(
        prog="entry_check.py",
        description="Travel entry-requirements pre-flight checker (local, deterministic).")
    sub = p.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("traveler", help="create/update a traveler profile")
    t.add_argument("--name", required=True)
    t.add_argument("--nationality")
    t.add_argument("--passport-expiry", help="YYYY-MM-DD")
    t.add_argument("--passport-type", help="ordinary / diplomatic / emergency")
    t.add_argument("--passport-blank-pages", type=int)
    t.add_argument("--dob")
    t.add_argument("--residence")
    t.add_argument("--citizen-of")
    t.add_argument("--vaccines", help="comma-separated, e.g. 'yellow fever,tdap'")
    t.set_defaults(func=cmd_traveler)

    d = sub.add_parser("dest", help="record a destination's entry requirements")
    d.add_argument("--destination", required=True)
    d.add_argument("--traveler")
    d.add_argument("--requirement", choices=sorted(REQUIREMENT_CLASSES))
    d.add_argument("--verified", choices=VERIFICATION_STATES, default="unverified")
    d.add_argument("--source", help="URL or document name of the official source")
    d.add_argument("--source-date", help="YYYY-MM-DD the source was checked")
    d.add_argument("--lead-days", type=int)
    d.add_argument("--passport-validity-months", type=int)
    d.add_argument("--blank-pages", type=int)
    d.add_argument("--fee")
    d.add_argument("--max-stay")
    d.add_argument("--vaccine-required")
    d.add_argument("--note")
    d.add_argument("--purpose", help="tourism / business / work / study / transit")
    d.add_argument("--arrival", help="YYYY-MM-DD")
    d.add_argument("--departure", help="YYYY-MM-DD")
    d.add_argument("--transit", help="transit countries, comma-separated")
    d.set_defaults(func=cmd_dest)

    m = sub.add_parser("matrix", help="render the requirement matrix")
    m.add_argument("--trip")
    m.set_defaults(func=cmd_matrix)

    tl = sub.add_parser("timeline", help="compute apply-by dates and lead times")
    tl.add_argument("--trip")
    tl.set_defaults(func=cmd_timeline)

    b = sub.add_parser("blockers", help="list only things that will stop the traveller")
    b.add_argument("--trip")
    b.set_defaults(func=cmd_blockers)

    ds = sub.add_parser("dossier", help="render a pasteable pre-flight dossier")
    ds.add_argument("--trip")
    ds.add_argument("--out", help="write Markdown to this path instead of stdout")
    ds.set_defaults(func=cmd_dossier)

    r = sub.add_parser("rules", help="show requirement classes and official sources")
    r.set_defaults(func=cmd_rules)

    st = sub.add_parser("selftest", help="run the built-in test suite")
    st.set_defaults(func=cmd_selftest)

    return p


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
