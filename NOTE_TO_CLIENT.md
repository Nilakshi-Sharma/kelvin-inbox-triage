# Note to Kelvin Home Appliances: support inbox, first version

**To:** Head of Customer Operations · **Re:** AI replies for the support inbox

Thank you for sending last Thursday's inbox and the ticket export. I ran everything on those 24 emails. Here is what I built, where I'd push back, and what I suggest for Monday.

## What I built

A tool that reads each email, works out what the customer wants, and does one of three things:

- **8 emails: a ready reply.** These are "when is my visit?" questions where the ticket export has the answer. The tool writes the reply using the exact date and time slot from the ticket, in Hinglish when the customer wrote in Hinglish. Your team reads it and sends it, which takes seconds instead of minutes.
- **14 emails: sent to the right person, with the reason.** For example: dispatch for "the technician hasn't come today", refunds for refund questions, and a senior person for safety issues and complaints. The most urgent ones are listed first.
- **2 emails: no reply.** One is a supplier's invoice (I've sent it to accounts) and the other is a vendor sales pitch.

Before anything is shown or stored, ID numbers and phone numbers are blanked out. You can see the result for all 24 emails in `out/review.md`.

## Where I'd push back

**1. Replying to every email automatically by Monday.** I'd advise against it. Of the 24 emails, 14 should not get an automatic reply, and some would cause real harm if they did:
- a microwave smelling of burning plastic (m11)
- a customer who says they will go to the consumer forum after three visits (m03)
- a technician who asked for ₹500 in cash (m20)
- a customer who emailed their Aadhaar number (m08)

A wrong answer to any of these costs you far more than a slow one.

**2. "Just send it all to the model."** The data includes Aadhaar and phone numbers, and those should not go to an outside service. I blank them out first.

The ticket export is also a 7 a.m. snapshot. The customer behind m01, m07 and m15 emailed three times that day about a technician who hadn't arrived. The export can't say where the technician is, and a cheerful "your visit is scheduled for today" would make things worse. These go to dispatch.

**3. Gaps in what was sent:**
- There are no refund records, so I can't answer refund questions (m02, m18).
- SR-40160 isn't in the export (m21).
- "SR-4011" is missing a digit (m14), and I won't guess which ticket it is.
- There are no sender email addresses, so I can only spot repeat contacts by ticket number.

## Three things for your attention that aren't about email

- A technician asked a customer for their Aadhaar by email (m08).
- A technician asked for cash "for parts" (m20).
- SR-39877 is marked closed, but the customer says it is leaking for the third time (m03).

## What I suggest for Monday

Your team runs the tool on the morning's inbox. They approve the ready replies first, then work through the urgent list.

In two weeks we look at how many drafts were sent unchanged. If that number is high, we can discuss letting one narrow type of reply go out on its own: confirming a visit date more than a day away.

To get there I need:
- read access to the live ticket system, instead of an export
- refund status
- sender email addresses
- your sign-off on the reply wording, including the Hinglish versions, which a native speaker on your team should check
