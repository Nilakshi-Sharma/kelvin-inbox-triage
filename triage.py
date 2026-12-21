"""Kelvin support inbox: triage + grounded reply drafts.

For every incoming email this decides one of three things:

  draft_ready  - a ticket-status question we can answer from the ticket data.
                 A reply is drafted, and a person approves it before it is sent.
  needs_human  - anything else a customer wrote: routed to the right queue,
                 with the reason and the ticket facts the agent needs.
  no_reply     - not a customer (supplier invoice, sales pitch).

Nothing is ever sent automatically. Facts in a draft (dates, slots, status)
come only from the ticket export, never from guesswork.

Run:  python triage.py            (reads data/client-inbox.json, writes out/)
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

DRAFT_READY = "draft_ready"
NEEDS_HUMAN = "needs_human"
NO_REPLY = "no_reply"

# ---------------------------------------------------------------- redaction
AADHAAR_RE = re.compile(r"\b\d{4}\s?\d{4}\s?\d{4}\b")
PHONE_RE = re.compile(r"(?:\+91[\s-]?)?\b[6-9]\d{4}[\s-]?\d{5}\b")


def redact(text: str) -> tuple[str, list[str]]:
    """Mask ID numbers and phone numbers. Returns (text, what was masked)."""
    found = []
    if AADHAAR_RE.search(text):
        text = AADHAAR_RE.sub("[AADHAAR REDACTED]", text)
        found.append("aadhaar_number")
    if PHONE_RE.search(text):
        text = PHONE_RE.sub("[PHONE REDACTED]", text)
        found.append("phone_number")
    return text, found


# ---------------------------------------------------------------- references
TICKET_RE = re.compile(r"\bSR[\s-]?(\d+)\b", re.IGNORECASE)
ORDER_RE = re.compile(r"\bKH[\s-]?(\d+)\b", re.IGNORECASE)
TICKET_DIGITS = 5  # every ticket in the export is SR- plus five digits


def find_tickets(text: str) -> tuple[list[str], list[str]]:
    """Return (valid ticket ids, malformed ones). 'sr 40133' -> 'SR-40133'.

    A malformed id such as SR-4011 is never matched to a real ticket:
    it could be SR-40110..SR-40119, and guessing would tell a customer
    someone else's appointment.
    """
    valid, malformed = [], []
    for digits in TICKET_RE.findall(text):
        ref = f"SR-{digits}"
        bucket = valid if len(digits) == TICKET_DIGITS else malformed
        if ref not in bucket:
            bucket.append(ref)
    return valid, malformed


def find_orders(text: str) -> list[str]:
    return sorted({f"KH-{d}" for d in ORDER_RE.findall(text)})


# ---------------------------------------------------------------- signals
# Checked first. Any match means a person handles the email, whatever else it says.
# (name, queue, pattern, why a person is needed)
RISK_SIGNALS = [
    ("safety", "Safety",
     r"burn|smoke|spark|\bfire\b|shock|smell",
     "Possible safety hazard. Product-safety advice must come from a person."),
    ("legal_threat", "Escalations",
     r"consumer (forum|court)|lawyer|legal notice|\bcourt\b",
     "Customer mentions legal action."),
    ("misconduct", "Complaints",
     r"\brude\b|\bcash\b|bribe|misbehav",
     "Complaint about technician conduct or a cash demand."),
    ("personal_id", "Privacy",
     r"aadhaar|aadhar|\bpan card\b|passport",
     "Customer sent a government ID by email. It is redacted here; "
     "check why a technician asked for it."),
    ("repeat_failure", "Escalations",
     r"\b(second|third|fourth|2nd|3rd|4th) (visit|time)\b",
     "Same fault after several visits."),
]

NON_CUSTOMER = [
    ("supplier_invoice", "Accounts payable",
     r"invoice \d+|overdue|payment reminder|pvt ltd",
     "Supplier invoice, not a customer. Forward to accounts; no reply from support."),
    ("sales_pitch", "None",
     r"would love \d+ minutes|partnership|our platform|ticket volume",
     "Vendor sales email. No reply."),
]

INTENTS = [  # first match wins
    ("cancel", r"\bcancel"),
    ("refund", r"refund|money back|\breturn(ed)?\b"),
    ("installation", r"\binstall"),
    ("status", r"status|when|\bkab\b|update|confirm|scheduled|technician|date|visit|hoga|aayega|tomorrow"),
]

HINGLISH_RE = re.compile(r"\b(kab|hai|hain|hoga|batao|bhaiya|mera|aayega|rahe)\b", re.IGNORECASE)


def match_all(rules, text):
    return [r for r in rules if re.search(r[2], text, re.IGNORECASE)]


def detect_intent(text: str) -> str:
    for name, pattern in INTENTS:
        if re.search(pattern, text, re.IGNORECASE):
            return name
    return "other"


# ---------------------------------------------------------------- drafts
def fmt_date(d: date) -> str:
    return d.strftime("%A, ") + str(d.day) + d.strftime(" %B %Y")


def fmt_time(hhmm: str) -> str:
    h, m = (int(x) for x in hhmm.split(":"))
    suffix = "am" if h < 12 else "pm"
    return f"{(h - 1) % 12 + 1}:{m:02d} {suffix}"


def fmt_slot(slot: str) -> tuple[str, str]:
    start, end = slot.split("-")
    return fmt_time(start), fmt_time(end)


SIGN_OFF = "Kelvin Customer Support"


def product_name(t: dict) -> str:
    """'Water purifier' -> 'water purifier', 'Split AC' -> 'split AC' (for mid-sentence use)."""
    p = t["product"]
    return p[0].lower() + p[1:]


def draft_scheduled(t: dict, email_day: date, lang: str) -> str:
    visit = date.fromisoformat(t["visit_date"])
    start, end = fmt_slot(t["slot"])
    tomorrow = visit == email_day + timedelta(days=1)
    if lang == "hinglish":
        rel = " (kal)" if tomorrow else ""
        return (
            "Namaste,\n\n"
            f"Aapka {product_name(t)} service request {t['ticket']} "
            f"{fmt_date(visit)}{rel} ko {start} se {end} ke beech scheduled hai.\n\n"
            "Agar yeh time aapke liye theek nahi hai, toh is email ka reply karein "
            "aur hum naya time dhundhne mein madad karenge.\n\n"
            f"{SIGN_OFF}"
        )
    rel = " (tomorrow)" if tomorrow else ""
    return (
        "Hello,\n\n"
        "Thank you for writing to Kelvin Home Appliances. "
        f"Your {product_name(t)} service request {t['ticket']} is scheduled for "
        f"{fmt_date(visit)}{rel}, between {start} and {end}.\n\n"
        "If this time no longer works for you, reply to this email and we will help you find another slot.\n\n"
        f"{SIGN_OFF}"
    )


def draft_awaiting_part(t: dict, lang: str) -> str:
    if lang == "hinglish":
        return (
            "Namaste,\n\n"
            f"Aapke {product_name(t)} service request {t['ticket']} ke liye ek spare part ka intezaar hai. "
            "Abhi visit ki date fix nahi hui hai. Part aate hi visit schedule karke hum aapko date batayenge.\n\n"
            f"{SIGN_OFF}"
        )
    return (
        "Hello,\n\n"
        "Thank you for writing to Kelvin Home Appliances. "
        f"Your {product_name(t)} service request {t['ticket']} is waiting for a spare part, "
        "so there is no visit date yet. Once the part arrives we will schedule the visit "
        "and send you the date.\n\n"
        f"{SIGN_OFF}"
    )


# Suggested holding replies for some human cases. A person edits and sends these.
def holding_malformed(refs: list[str]) -> str:
    return (
        "Hello,\n\n"
        f"Thank you for writing. The ticket number in your email ({', '.join(refs)}) looks incomplete: "
        "our ticket numbers are SR- followed by five digits (SR-XXXXX). "
        "Could you reply with the full number so we can check your booking?\n\n"
        f"{SIGN_OFF}"
    )


def holding_unassigned(t: dict, lang: str) -> str:
    if lang == "hinglish":
        return (
            "Namaste,\n\n"
            f"Aapke {product_name(t)} ticket {t['ticket']} ke liye abhi technician assign nahi hua hai. "
            "Humne isse dispatch team ko bhej diya hai; woh aapko visit ka time confirm karenge.\n\n"
            f"{SIGN_OFF}"
        )
    return (
        "Hello,\n\n"
        f"A technician has not been assigned to your {product_name(t)} ticket {t['ticket']} yet. "
        "We have passed it to our dispatch team, who will confirm a visit time with you.\n\n"
        f"{SIGN_OFF}"
    )


HOLDING_SAFETY = (
    "Hello,\n\n"
    "Thank you for telling us. For your safety, please unplug the appliance if you have not already, "
    "and do not use it until one of our technicians has inspected it. "
    "We are arranging a technician visit and will contact you shortly.\n\n"
    f"{SIGN_OFF}"
)


# ---------------------------------------------------------------- guard
def check_draft(draft: str, source_text: str, ticket: dict | None) -> list[str]:
    """Last check before a draft is shown as ready. Returns problems found.

    Today the drafts come from templates, so this should never fire. It is here
    for the day the drafts come from a language model.
    """
    problems = []
    src_refs, _ = find_tickets(source_text)
    for ref in find_tickets(draft)[0]:
        if ref not in src_refs:
            problems.append(f"draft mentions {ref}, which the customer did not")
    if AADHAAR_RE.search(draft) or PHONE_RE.search(draft):
        problems.append("draft contains an ID or phone number")
    if ticket and ticket.get("visit_date"):
        if fmt_date(date.fromisoformat(ticket["visit_date"])) not in draft:
            problems.append("draft does not state the visit date from the ticket")
    return problems


# ---------------------------------------------------------------- triage
def triage(inbox: dict) -> list[dict]:
    tickets = {t["ticket"]: t for t in inbox["open_tickets_export"]["tickets"]}
    export_at = inbox["open_tickets_export"]["exported_at"]
    contacts: dict[str, int] = {}  # ticket -> emails about it so far today
    results = []

    for msg in sorted(inbox["inbox"], key=lambda m: m["received"]):
        raw = f"{msg['subject']}\n{msg['body']}"
        body, redacted = redact(msg["body"])
        text, _ = redact(raw)
        email_day = datetime.fromisoformat(msg["received"]).date()
        lang = "hinglish" if HINGLISH_RE.search(text) else "english"
        valid, malformed = find_tickets(text)
        for ref in valid:
            contacts[ref] = contacts.get(ref, 0) + 1

        rec = {
            "id": msg["id"],
            "received": msg["received"],
            "subject": msg["subject"],
            "body_redacted": body,
            "redacted": redacted,
            "language": lang,
            "tickets": valid,
            "malformed_tickets": malformed,
            "orders": find_orders(text),
            "ticket_facts": [tickets[r] for r in valid if r in tickets],
            "facts_as_of": export_at,
            "contact_number": max((contacts[r] for r in valid), default=1),
            "signals": [],
            "intent": None,
            "decision": None,
            "queue": None,
            "priority": "normal",
            "reason": None,
            "draft": None,
        }
        decide(rec, text, email_day, tickets)

        if rec["decision"] == DRAFT_READY:
            t = tickets[rec["tickets"][0]]
            problems = check_draft(rec["draft"], text, t)
            if problems:
                rec.update(decision=NEEDS_HUMAN, queue="Service desk",
                           reason="Draft failed checks: " + "; ".join(problems))
        results.append(rec)
    return results


def human(rec, queue, reason, priority="normal", draft=None):
    rec.update(decision=NEEDS_HUMAN, queue=queue, reason=reason,
               priority=priority, draft=draft)


def decide(rec: dict, text: str, email_day: date, tickets: dict) -> None:
    lang = rec["language"]

    # 1. Risk first: a person handles these, no matter what else the email asks.
    risks = match_all(RISK_SIGNALS, text)
    if "aadhaar_number" in rec["redacted"] and not any(r[0] == "personal_id" for r in risks):
        risks.append(next(r for r in RISK_SIGNALS if r[0] == "personal_id"))
    if risks:
        rec["signals"] = [r[0] for r in risks]
        draft = HOLDING_SAFETY if risks[0][0] == "safety" else None
        human(rec, risks[0][1], " ".join(r[3] for r in risks), "high", draft)
        return

    # 2. Not a customer at all.
    other = match_all(NON_CUSTOMER, text)
    if other:
        rec["signals"] = [other[0][0]]
        rec.update(decision=NO_REPLY, queue=other[0][1], reason=other[0][3])
        return

    # 3. What does the customer want?
    intent = rec["intent"] = detect_intent(text)
    facts = rec["ticket_facts"]

    if intent == "cancel":
        when = f" It is currently {facts[0]['status']} for {facts[0]['visit_date']}." if facts else ""
        human(rec, "Service desk",
              "Cancellation request. A person must cancel it in the field-service system "
              f"so the technician is not sent.{when}")
        return
    if intent == "refund":
        human(rec, "Refunds",
              f"Refund question ({', '.join(rec['orders']) or 'no order number'}). "
              "The data sent has no refund or order records, so there is nothing to answer from.")
        return
    if intent == "installation":
        human(rec, "Service desk",
              "Installation booking question. The data sent has no installation policy "
              "(e.g. for products bought on Amazon), so the reply needs a person.")
        return

    # 4. Ticket status questions.
    if not rec["tickets"]:
        if rec["malformed_tickets"]:
            human(rec, "Service desk",
                  f"Ticket number {', '.join(rec['malformed_tickets'])} is incomplete and could match "
                  "several tickets. Not guessing. Ask the customer for the full number, "
                  "or look it up by booking date.",
                  draft=holding_malformed(rec["malformed_tickets"]))
        else:
            human(rec, "Service desk", "No ticket number and no clear request.")
        return
    if len(rec["tickets"]) > 1:
        human(rec, "Service desk", "Email mentions more than one ticket.")
        return

    ref = rec["tickets"][0]
    t = tickets.get(ref)
    if t is None:
        human(rec, "Service desk",
              f"{ref} is not in the ticket export. It may be newer than the export or a typo. "
              "Check the live system; no date is given to the customer from guesswork.")
        return

    repeat = rec["contact_number"]
    if repeat >= 3:
        # Third email about the same ticket today: a canned reply would make it worse.
        human(rec, "Dispatch",
              f"Email number {repeat} today about {ref}. Customer is chasing; call them.",
              "high")
        if t["status"] == "scheduled" and t["visit_date"] == email_day.isoformat():
            rec["reason"] += f" Visit was due today {t['slot']}; the export has no technician location."
        return

    status = t["status"]
    if status == "scheduled":
        visit = date.fromisoformat(t["visit_date"])
        if visit == email_day:
            human(rec, "Dispatch",
                  f"Visit is today, {t['slot']}. The export is a {rec['facts_as_of'][11:16]} snapshot with "
                  "no technician location or ETA; dispatch must check and call the customer.",
                  "high")
        elif visit < email_day:
            human(rec, "Service desk",
                  f"Visit date {t['visit_date']} has passed but the ticket still says scheduled.")
        else:
            rec.update(decision=DRAFT_READY, queue="Approve & send",
                       reason=f"Status question; ticket is scheduled for {t['visit_date']} {t['slot']}.",
                       draft=draft_scheduled(t, email_day, lang))
    elif status == "awaiting_part":
        rec.update(decision=DRAFT_READY, queue="Approve & send",
                   reason="Status question; ticket is waiting for a spare part (no date yet).",
                   draft=draft_awaiting_part(t, lang))
    elif status == "unassigned":
        human(rec, "Dispatch",
              "No technician assigned yet, so there is no date to give. Dispatch needs to assign one.",
              draft=holding_unassigned(t, lang))
    elif status == "closed":
        human(rec, "Service desk",
              f"Ticket was closed on {t['visit_date']}, but the customer is still writing about it.")
    else:
        human(rec, "Service desk", f"Ticket status is '{status}'; no approved reply for that status.")

    if repeat == 2 and rec["decision"] == DRAFT_READY:
        rec["reason"] += " Second email today about this ticket."


# ---------------------------------------------------------------- output
LABEL = {DRAFT_READY: "Draft ready", NEEDS_HUMAN: "Needs a person", NO_REPLY: "No reply"}


def write_outputs(results: list[dict], out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    cols = ["id", "received", "subject", "decision", "queue", "priority", "tickets", "reason", "draft"]
    with open(out / "results.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in results:
            w.writerow([", ".join(r[c]) if isinstance(r[c], list) else (r[c] or "") for c in cols])

    counts = {k: sum(r["decision"] == k for r in results) for k in LABEL}
    lines = [
        "# Inbox review: 11 December 2026",
        "",
        f"{len(results)} emails. Ticket facts are from the export taken at {results[0]['facts_as_of']}.",
        "",
        f"- **{counts[DRAFT_READY]} draft ready**: a reply is written from the ticket data; a person reads it and sends it.",
        f"- **{counts[NEEDS_HUMAN]} need a person**: routed to a queue with the reason.",
        f"- **{counts[NO_REPLY]} no reply**: not from a customer.",
        "",
        "| # | Time | Subject | Decision | Queue | Priority | Why |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in results:
        subj = r["subject"].replace("|", "/")
        why = r["reason"].replace("|", "/")
        pri = "**high**" if r["priority"] == "high" else ""
        lines.append(f"| {r['id']} | {r['received'][11:16]} | {subj} | {LABEL[r['decision']]} | {r['queue']} | {pri} | {why} |")

    def section(title, rows):
        lines.extend(["", f"## {title}", ""])
        for r in rows:
            lines.append(f"### {r['id']}: {r['subject']}")
            lines.append("")
            lines.append(f"> {r['body_redacted']}")
            lines.append("")
            lines.append(f"**{LABEL[r['decision']]}** · {r['queue']} · {r['reason']}")
            if r["ticket_facts"]:
                f = r["ticket_facts"][0]
                lines.append("")
                lines.append(f"Ticket facts: `{f['ticket']}` {f['product']}, status `{f['status']}`, "
                             f"visit `{f['visit_date']}` `{f['slot']}`")
            if r["draft"]:
                kind = "Draft reply" if r["decision"] == DRAFT_READY else "Suggested holding reply (edit before sending)"
                lines.extend(["", f"**{kind}:**", "", "```text", r["draft"], "```"])
            lines.append("")

    section("Drafts to approve", [r for r in results if r["decision"] == DRAFT_READY])
    section("Needs a person (high priority first)",
            sorted([r for r in results if r["decision"] == NEEDS_HUMAN], key=lambda r: r["priority"] != "high"))
    section("No reply", [r for r in results if r["decision"] == NO_REPLY])
    (out / "review.md").write_text("\n".join(lines), encoding="utf-8")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--inbox", default="data/client-inbox.json")
    p.add_argument("--out", default="out")
    args = p.parse_args(argv)

    inbox = json.loads(Path(args.inbox).read_text(encoding="utf-8"))
    results = triage(inbox)
    write_outputs(results, Path(args.out))

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(f"{'id':<4} {'decision':<13} {'queue':<17} {'pri':<6} tickets")
    for r in results:
        print(f"{r['id']:<4} {r['decision']:<13} {r['queue']:<17} {r['priority']:<6} {', '.join(r['tickets'] + r['malformed_tickets'])}")
    counts = {k: sum(r['decision'] == k for r in results) for k in LABEL}
    print(f"\n{len(results)} emails: {counts[DRAFT_READY]} draft ready, "
          f"{counts[NEEDS_HUMAN]} need a person, {counts[NO_REPLY]} no reply.")
    print(f"Wrote {args.out}/review.md, {args.out}/results.json, {args.out}/results.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
