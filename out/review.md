# Inbox review: 11 December 2026

24 emails. Ticket facts are from the export taken at 2026-12-11T07:00:00+05:30.

- **8 draft ready**: a reply is written from the ticket data; a person reads it and sends it.
- **14 need a person**: routed to a queue with the reason.
- **2 no reply**: not from a customer.

| # | Time | Subject | Decision | Queue | Priority | Why |
|---|---|---|---|---|---|---|
| m01 | 08:02 | Where is my technician? | Needs a person | Dispatch | **high** | Visit is today, 10:00-13:00. The export is a 07:00 snapshot with no technician location or ETA; dispatch must check and call the customer. |
| m02 | 08:15 | Refund | Needs a person | Refunds |  | Refund question (KH-77821). The data sent has no refund or order records, so there is nothing to answer from. |
| m03 | 08:31 | washing machine leaking AGAIN | Needs a person | Escalations | **high** | Customer mentions legal action. Same fault after several visits. |
| m04 | 08:47 | technician kab aayega | Needs a person | Dispatch |  | No technician assigned yet, so there is no date to give. Dispatch needs to assign one. |
| m05 | 09:05 | Status of my service request | Draft ready | Approve & send |  | Status question; ticket is scheduled for 2026-12-12 14:00-17:00. |
| m06 | 09:20 | Invoice 2291 – payment reminder | No reply | Accounts payable |  | Supplier invoice, not a customer. Forward to accounts; no reply from support. |
| m07 | 09:41 | Re: Where is my technician? | Needs a person | Dispatch | **high** | Visit is today, 10:00-13:00. The export is a 07:00 snapshot with no technician location or ETA; dispatch must check and call the customer. |
| m08 | 10:02 | Warranty claim documents | Needs a person | Privacy | **high** | Customer sent a government ID by email. It is redacted here; check why a technician asked for it. |
| m09 | 10:18 | When will my service happen | Draft ready | Approve & send |  | Status question; ticket is scheduled for 2026-12-15 10:00-13:00. |
| m10 | 10:33 | Status | Draft ready | Approve & send |  | Status question; ticket is waiting for a spare part (no date yet). |
| m11 | 10:59 | Burning smell from the microwave | Needs a person | Safety | **high** | Possible safety hazard. Product-safety advice must come from a person. |
| m12 | 11:14 | Service request status | Draft ready | Approve & send |  | Status question; ticket is scheduled for 2026-12-12 10:00-13:00. |
| m13 | 11:40 | Cancel my service request | Needs a person | Service desk |  | Cancellation request. A person must cancel it in the field-service system so the technician is not sent. It is currently scheduled for 2026-12-12. |
| m14 | 12:05 | Status update needed | Needs a person | Service desk |  | Ticket number SR-4011 is incomplete and could match several tickets. Not guessing. Ask the customer for the full number, or look it up by booking date. |
| m15 | 12:22 | Re: Re: Where is my technician? | Needs a person | Dispatch | **high** | Email number 3 today about SR-40112. Customer is chasing; call them. Visit was due today 10:00-13:00; the export has no technician location. |
| m16 | 12:48 | Partnership | No reply | None |  | Vendor sales email. No reply. |
| m17 | 13:10 | Technician visit | Draft ready | Approve & send |  | Status question; ticket is scheduled for 2026-12-12 14:00-17:00. |
| m18 | 13:36 | Refund status KH-77960 | Needs a person | Refunds |  | Refund question (KH-77960). The data sent has no refund or order records, so there is nothing to answer from. |
| m19 | 14:02 | Status | Draft ready | Approve & send |  | Status question; ticket is scheduled for 2026-12-13 10:00-13:00. |
| m20 | 14:25 | Wrong technician behaviour | Needs a person | Complaints | **high** | Complaint about technician conduct or a cash demand. |
| m21 | 15:01 | Service date? | Needs a person | Service desk |  | SR-40160 is not in the ticket export. It may be newer than the export or a typo. Check the live system; no date is given to the customer from guesswork. |
| m22 | 15:30 | Status please | Draft ready | Approve & send |  | Status question; ticket is scheduled for 2026-12-12 10:00-13:00. Second email today about this ticket. |
| m23 | 16:12 | Geyser installation | Needs a person | Service desk |  | Installation booking question. The data sent has no installation policy (e.g. for products bought on Amazon), so the reply needs a person. |
| m24 | 16:40 | service request | Draft ready | Approve & send |  | Status question; ticket is scheduled for 2026-12-14 14:00-17:00. |

## Drafts to approve

### m05: Status of my service request

> Hi, could you share the status of SR-40087? Thanks.

**Draft ready** · Approve & send · Status question; ticket is scheduled for 2026-12-12 14:00-17:00.

Ticket facts: `SR-40087` Split AC, status `scheduled`, visit `2026-12-12` `14:00-17:00`

**Draft reply:**

```text
Hello,

Thank you for writing to Kelvin Home Appliances. Your split AC service request SR-40087 is scheduled for Saturday, 12 December 2026 (tomorrow), between 2:00 pm and 5:00 pm.

If this time no longer works for you, reply to this email and we will help you find another slot.

Kelvin Customer Support
```

### m09: When will my service happen

> Ticket SR-40155. Please confirm the date.

**Draft ready** · Approve & send · Status question; ticket is scheduled for 2026-12-15 10:00-13:00.

Ticket facts: `SR-40155` Dishwasher, status `scheduled`, visit `2026-12-15` `10:00-13:00`

**Draft reply:**

```text
Hello,

Thank you for writing to Kelvin Home Appliances. Your dishwasher service request SR-40155 is scheduled for Tuesday, 15 December 2026, between 10:00 am and 1:00 pm.

If this time no longer works for you, reply to this email and we will help you find another slot.

Kelvin Customer Support
```

### m10: Status

> SR-40102 status please

**Draft ready** · Approve & send · Status question; ticket is waiting for a spare part (no date yet).

Ticket facts: `SR-40102` Chimney, status `awaiting_part`, visit `None` `None`

**Draft reply:**

```text
Hello,

Thank you for writing to Kelvin Home Appliances. Your chimney service request SR-40102 is waiting for a spare part, so there is no visit date yet. Once the part arrives we will schedule the visit and send you the date.

Kelvin Customer Support
```

### m12: Service request status

> Can you tell me when SR-40099 is scheduled? I need to take leave from work.

**Draft ready** · Approve & send · Status question; ticket is scheduled for 2026-12-12 10:00-13:00.

Ticket facts: `SR-40099` Refrigerator, status `scheduled`, visit `2026-12-12` `10:00-13:00`

**Draft reply:**

```text
Hello,

Thank you for writing to Kelvin Home Appliances. Your refrigerator service request SR-40099 is scheduled for Saturday, 12 December 2026 (tomorrow), between 10:00 am and 1:00 pm.

If this time no longer works for you, reply to this email and we will help you find another slot.

Kelvin Customer Support
```

### m17: Technician visit

> My service SR-40144 - is it confirmed for tomorrow?

**Draft ready** · Approve & send · Status question; ticket is scheduled for 2026-12-12 14:00-17:00.

Ticket facts: `SR-40144` Split AC, status `scheduled`, visit `2026-12-12` `14:00-17:00`

**Draft reply:**

```text
Hello,

Thank you for writing to Kelvin Home Appliances. Your split AC service request SR-40144 is scheduled for Saturday, 12 December 2026 (tomorrow), between 2:00 pm and 5:00 pm.

If this time no longer works for you, reply to this email and we will help you find another slot.

Kelvin Customer Support
```

### m19: Status

> Hi, SR-40118, any update?

**Draft ready** · Approve & send · Status question; ticket is scheduled for 2026-12-13 10:00-13:00.

Ticket facts: `SR-40118` Water purifier, status `scheduled`, visit `2026-12-13` `10:00-13:00`

**Draft reply:**

```text
Hello,

Thank you for writing to Kelvin Home Appliances. Your water purifier service request SR-40118 is scheduled for Sunday, 13 December 2026, between 10:00 am and 1:00 pm.

If this time no longer works for you, reply to this email and we will help you find another slot.

Kelvin Customer Support
```

### m22: Status please

> SR-40099 again. Is it tomorrow or not?

**Draft ready** · Approve & send · Status question; ticket is scheduled for 2026-12-12 10:00-13:00. Second email today about this ticket.

Ticket facts: `SR-40099` Refrigerator, status `scheduled`, visit `2026-12-12` `10:00-13:00`

**Draft reply:**

```text
Hello,

Thank you for writing to Kelvin Home Appliances. Your refrigerator service request SR-40099 is scheduled for Saturday, 12 December 2026 (tomorrow), between 10:00 am and 1:00 pm.

If this time no longer works for you, reply to this email and we will help you find another slot.

Kelvin Customer Support
```

### m24: service request

> sr 40133 kab hoga please batao

**Draft ready** · Approve & send · Status question; ticket is scheduled for 2026-12-14 14:00-17:00.

Ticket facts: `SR-40133` Microwave, status `scheduled`, visit `2026-12-14` `14:00-17:00`

**Draft reply:**

```text
Namaste,

Aapka microwave service request SR-40133 Monday, 14 December 2026 ko 2:00 pm se 5:00 pm ke beech scheduled hai.

Agar yeh time aapke liye theek nahi hai, toh is email ka reply karein aur hum naya time dhundhne mein madad karenge.

Kelvin Customer Support
```


## Needs a person (high priority first)

### m01: Where is my technician?

> My AC service was booked for today between 10 and 1. Nobody has called. Ticket SR-40112. Please tell me when he will come.

**Needs a person** · Dispatch · Visit is today, 10:00-13:00. The export is a 07:00 snapshot with no technician location or ETA; dispatch must check and call the customer.

Ticket facts: `SR-40112` Split AC, status `scheduled`, visit `2026-12-11` `10:00-13:00`

### m03: washing machine leaking AGAIN

> This is the third visit. Third. The technician replaced the same pipe twice and it is leaking again. If this is not fixed this week I am going to the consumer forum. SR-39877. Call me on [PHONE REDACTED].

**Needs a person** · Escalations · Customer mentions legal action. Same fault after several visits.

Ticket facts: `SR-39877` Front-load washer, status `closed`, visit `2026-12-04` `10:00-13:00`

### m07: Re: Where is my technician?

> Following up on my earlier mail. Still nobody. SR-40112. It is 9:40 now.

**Needs a person** · Dispatch · Visit is today, 10:00-13:00. The export is a 07:00 snapshot with no technician location or ETA; dispatch must check and call the customer.

Ticket facts: `SR-40112` Split AC, status `scheduled`, visit `2026-12-11` `10:00-13:00`

### m08: Warranty claim documents

> Attaching my Aadhaar for the warranty claim as your technician asked. Aadhaar no [AADHAAR REDACTED]. Ticket SR-40141. Invoice also attached.

**Needs a person** · Privacy · Customer sent a government ID by email. It is redacted here; check why a technician asked for it.

Ticket facts: `SR-40141` Front-load washer, status `awaiting_documents`, visit `None` `None`

### m11: Burning smell from the microwave

> The microwave started smelling of burning plastic while heating milk and the display went off. I have unplugged it. Is it safe to use? Do I need a technician? Model KMW-25, bought in October.

**Needs a person** · Safety · Possible safety hazard. Product-safety advice must come from a person.

**Suggested holding reply (edit before sending):**

```text
Hello,

Thank you for telling us. For your safety, please unplug the appliance if you have not already, and do not use it until one of our technicians has inspected it. We are arranging a technician visit and will contact you shortly.

Kelvin Customer Support
```

### m15: Re: Re: Where is my technician?

> Third mail. SR-40112. I took the day off for this. Very disappointed.

**Needs a person** · Dispatch · Email number 3 today about SR-40112. Customer is chasing; call them. Visit was due today 10:00-13:00; the export has no technician location.

Ticket facts: `SR-40112` Split AC, status `scheduled`, visit `2026-12-11` `10:00-13:00`

### m20: Wrong technician behaviour

> The technician who came yesterday for SR-40093 was rude to my mother and asked for ₹500 extra in cash 'for parts'. Is this your policy?

**Needs a person** · Complaints · Complaint about technician conduct or a cash demand.

Ticket facts: `SR-40093` Front-load washer, status `closed`, visit `2026-12-10` `10:00-13:00`

### m02: Refund

> I returned the mixer grinder on 2 December, courier picked it up. Still no refund. Order KH-77821.

**Needs a person** · Refunds · Refund question (KH-77821). The data sent has no refund or order records, so there is nothing to answer from.

### m04: technician kab aayega

> Bhaiya mera fridge repair ka ticket SR-40130 hai, technician kab aayega? Kal se wait kar rahe hain.

**Needs a person** · Dispatch · No technician assigned yet, so there is no date to give. Dispatch needs to assign one.

Ticket facts: `SR-40130` Refrigerator, status `unassigned`, visit `None` `None`

**Suggested holding reply (edit before sending):**

```text
Namaste,

Aapke refrigerator ticket SR-40130 ke liye abhi technician assign nahi hua hai. Humne isse dispatch team ko bhej diya hai; woh aapko visit ka time confirm karenge.

Kelvin Customer Support
```

### m13: Cancel my service request

> Please cancel SR-40126, I got it fixed locally.

**Needs a person** · Service desk · Cancellation request. A person must cancel it in the field-service system so the technician is not sent. It is currently scheduled for 2026-12-12.

Ticket facts: `SR-40126` Top-load washer, status `scheduled`, visit `2026-12-12` `14:00-17:00`

### m14: Status update needed

> SR-4011 status please, booked on Monday.

**Needs a person** · Service desk · Ticket number SR-4011 is incomplete and could match several tickets. Not guessing. Ask the customer for the full number, or look it up by booking date.

**Suggested holding reply (edit before sending):**

```text
Hello,

Thank you for writing. The ticket number in your email (SR-4011) looks incomplete: our ticket numbers are SR- followed by five digits (SR-XXXXX). Could you reply with the full number so we can check your booking?

Kelvin Customer Support
```

### m18: Refund status KH-77960

> Returned the air fryer last week. When will I get my money back?

**Needs a person** · Refunds · Refund question (KH-77960). The data sent has no refund or order records, so there is nothing to answer from.

### m21: Service date?

> Ticket SR-40160, when is the visit?

**Needs a person** · Service desk · SR-40160 is not in the ticket export. It may be newer than the export or a typo. Check the live system; no date is given to the customer from guesswork.

### m23: Geyser installation

> I want to book installation for a new geyser I bought from Amazon. How do I do that?

**Needs a person** · Service desk · Installation booking question. The data sent has no installation policy (e.g. for products bought on Amazon), so the reply needs a person.


## No reply

### m06: Invoice 2291 – payment reminder

> Dear team, this is a reminder that invoice 2291 for compressor spares (Lot 14) is overdue by 21 days. Kindly arrange payment. Regards, Accounts, Sharma Cooling Components Pvt Ltd.

**No reply** · Accounts payable · Supplier invoice, not a customer. Forward to accounts; no reply from support.

### m16: Partnership

> Hi, we run an AI customer support platform used by 200+ brands. Would love 15 minutes to show you how we can cut your ticket volume by 60%.

**No reply** · None · Vendor sales email. No reply.
