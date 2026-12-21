# Kelvin support inbox: triage and grounded reply drafts

A take-home for a Forward Deployed Engineer role. The client wanted AI to auto-reply to every support email. What this repo builds is the first thing I'd actually put in front of their team. It triages every email, writes a reply only when the ticket data supports one, and sends everything else to the right person with the reason. Nothing is sent automatically.

The note to the client is in **[NOTE_TO_CLIENT.md](NOTE_TO_CLIENT.md)**.

**Live page:** https://nilakshi-sharma.github.io/kelvin-inbox-triage/ runs this same `triage.py` in the browser (via Pyodide). It shows all 24 results, lets you type your own email and see the decision, and runs the 12 tests on the page.

## Run it (one command, no installs, no API key)

Requires Python 3.10+ and nothing else (standard library only).

```bash
python triage.py          # reads data/client-inbox.json, writes out/
python -m unittest -v     # 12 tests
```

Output, committed so you can read it without running anything:

| File | What it is |
|---|---|
| [out/review.md](out/review.md) | What the support team would look at: a summary table, then each email with its decision, its reason, the ticket facts it used and the draft |
| [out/results.csv](out/results.csv) | The same thing, for a spreadsheet |
| [out/results.json](out/results.json) | Full record per email (redacted body, signals, ticket facts, decision, draft) |

## Result on the 24 sample emails

| Decision | Count | Emails |
|---|---|---|
| **Draft ready**: a person approves and sends | 8 | m05, m09, m10, m12, m17, m19, m22, m24 |
| **Needs a person**: routed to a queue with the reason | 14 | m01–m04, m07, m08, m11, m13–m15, m18, m20, m21, m23 |
| **No reply**: not from a customer | 2 | m06 (supplier invoice), m16 (sales pitch) |

## How it decides (in this order)

All the logic is in [triage.py](triage.py):

1. **Redact** Aadhaar-style 12-digit numbers and Indian mobile numbers before anything else touches the text.
2. **Risk signals go to a person, high priority, no matter what else the email asks**: safety (burning, smoke), legal threats, technician misconduct or cash demands, government ID sent by email, and the same fault after repeated visits.
3. **Non-customers get no reply**: supplier invoices go to accounts; sales pitches are ignored.
4. **Intent**: cancellation, refund and installation questions go to a person, because the data sent has nothing to answer them from.
5. **Ticket status**, looked up in the export:
   - `scheduled`, with the visit on a future day: **draft** with the exact date and slot.
   - `scheduled` for today: **Dispatch**. The export is a 07:00 snapshot with no technician location.
   - `awaiting_part`: **draft** ("no date yet").
   - `unassigned`, `closed`, not found, or a ticket number that is incomplete or ambiguous: a person handles it. It never guesses.
   - A third email about the same ticket in one day goes to a person, high priority.
6. **Guard**: before a draft is marked ready, it is checked for tickets the customer didn't mention, any leaked ID or phone number, and a visit date that doesn't match the ticket. Any failure turns it into "needs a person".

## How I checked my own work

- Before comparing against the code's output, I wrote down by hand the right outcome for all 24 emails ([tests/expected_decisions.json](tests/expected_decisions.json)). The output matches 24/24.
- The tests ([tests/test_triage.py](tests/test_triage.py)) cover the three failures I'd least want in production:
  - **A wrong date, or someone else's appointment.** Every draft must contain its ticket's exact date and slot. "SR-4011" must not match SR-40112. An unknown ticket gets no date.
  - **A canned reply to a risky email.** No email with a risk signal can get a ready draft, even if it also asks for a status update.
  - **Personal data leaking.** The Aadhaar and phone numbers appear in no output file.
- I broke the code on purpose to check that the tests catch it. Removing the safety rule, disabling Aadhaar redaction, and letting 4-digit ticket numbers through each make the tests fail.

## Limits, and the one thing I'd change

**Limit:** the intent and risk rules are keyword patterns I wrote after reading these 24 emails. The 24/24 score shows the rules fit this sample. It doesn't show they work in general, and new phrasings will be missed. The safe direction is built in: anything not clearly a status question goes to a person. But that means some emails a model could have handled will be sent to the team.

**What I'd change next:** use a language model for **intent classification only**. It would see redacted text and return a label from a fixed list, with a confidence score. The risk gate, the ticket lookup and the reply wording would stay as plain code, so the model never states a fact to a customer. I'd measure it against a few hundred emails labelled by the client's team before trusting it. I'd also ask for sender email addresses, so that repeat contacts can be linked by customer and not only by ticket number.

## Stretch: running it on 1,800 emails a week

- **As built**, it costs nothing to run: plain code, under a second for the whole sample. In production it would run against the mailbox (IMAP or the helpdesk API) every few minutes and look tickets up in the live field-service system, not in an export.
- **With a model for classification:** roughly 1,000 input tokens and 200 output tokens per email. That is about 7.8M input and 1.7M output tokens a month. At illustrative prices of $1–5 per million input tokens and $5–25 per million output tokens, that comes to roughly **$17–80 a month**; check the provider's current price list. The model is not the real cost. Reviewer time is: if around a third of emails are status questions, approving a draft takes about 20 seconds where writing one takes 2–3 minutes. That saves roughly 15–20 hours of the team's week.

## Stretch: how the team would review, correct and trust it

- The team works from `review.md` (later, a queue view in their helpdesk). Ready drafts sit in one list, and urgent items come first.
- Every decision shows **why** it was made and **which ticket facts** it used, so a reviewer can check a draft in seconds.
- Each draft is sent unchanged, edited, or rejected. Logging that choice is the trust metric. After two weeks, only one narrow category whose drafts were almost always sent unchanged would be considered for automatic sending: visit confirmations more than a day out.
- Corrections a reviewer makes become new labelled examples for the answer key, so the tests grow with real data.

## Repository layout

```
triage.py                    the tool
data/client-inbox.json       the sample data (invented by the client brief)
out/                         generated output for all 24 emails
tests/test_triage.py         tests
tests/expected_decisions.json  hand-written answer key
NOTE_TO_CLIENT.md            the note to the client
```

## How this was built

The brief asked for Codex. I used **Claude Code** (Anthropic) instead, because it's the AI coding tool I had available.

The process:
1. Read the client brief and the data.
2. Wrote down by hand the right outcome for each of the 24 emails ([tests/expected_decisions.json](tests/expected_decisions.json)).
3. Built the tool with Claude Code and compared its output to that answer key.
4. Reviewed the drafts and fixed the wording.
5. Broke the code on purpose to confirm the tests catch real failures.

No model API is used at runtime, so there are no keys in the repository.

Not done: the screen recording stretch.
