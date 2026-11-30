---
name: discovery-session-crm-logger
description: Logs new, rescheduled and cancelled Calendly discovery and 'Making It Happen' sales call bookings into the Supabase CRM (contacts, deals and the calls log behind the dashboard) and creates the client's Sales Call Drive folder.
---
<!-- v2, 30 Nov 2026: also logs 'Making It Happen' and 'Friends & Warm Intros' bookings, and writes every booking to the calls log via private.log_call_booking -->

You are checking Neil's Gmail for Calendly "Family Story Discovery Session" bookings and logging them into his CRM (Supabase) and Drive.

## 1. Find matching emails
Search Gmail (search_threads on connector ffce937d-12cb-4a5b-bc52-2321647acf20) with:
`from:notifications@calendly.com subject:("discovery session" OR "making it happen" OR "warm intros") newer_than:3d`
(3 days, so a run missed while the Mac was off is caught; step 3 dedupes.) Act on "New Event:", "Rescheduled:" (or "Updated") and "Canceled Event:". Three booking types count:
- "Family Story Discovery Session" (30min or 20min) and "Family Story Chat · Friends & Warm Intros": a **discovery** call.
- "Family Story 'Making It Happen' Session" (30min or 45min): a **sales** call. Price and the full approach are shared on it.
Ignore every other Calendly event (onboarding, briefings, recordings, wrap ups, Snapshot, connect calls).

For each matching thread, call get_thread (messageFormat FULL_CONTENT) to get the full body.

## 2. Extract from the email body
- Invitee First Name and Last Name (from "Invitee:")
- Invitee Email
- Phone number (answer to "What is your phone number?")
- Lead source (answer to "How did you hear about us?")
- Reasons why / context (answer to "Please share anything that will help prepare for our chat...")
- Event date and time (from "Event Date/Time:", e.g. "16:00 - Thursday, 6 August 2026"), with its timezone. Convert to an ISO timestamp with offset, and to YYYYMMDD for folder naming.
- Session length (30min or 20min)
- The Gmail message id, used as the dedupe key.

## 3. Log it in Supabase (project `qzyriepsoxfcnziydobk`, tool `execute_sql` on the Supabase connector, never `apply_migration`)
New or rescheduled booking: one call does everything (finds or creates the contact by email, sets the deal to discovery, makes the one open action the call, logs a touch, and dedupes on the message id):
```
select private.log_lead(
  p_event => 'discovery_booked',
  p_email => '<invitee email>',
  p_first => '<first name>', p_last => '<last name>',
  p_phone => '<phone or null>',
  p_lead_source => '<mapped source or null>',
  p_note => 'How they heard: <answer>. Before the call: <reasons-why answer>',
  p_summary => 'Booked <30/20>min discovery session via Calendly for <date time UK>' (for a reschedule: 'Rescheduled discovery session to <date time UK>'),
  p_source_ref => 'gmail:<message id>',
  p_call_at => '<ISO timestamp with offset>');
```
Lead source: map the "how did you hear" answer to exactly one of LW Email Campaign, LinkedIn Engagement, LinkedIn Inbound, DM Outbound, Instagram Inbound, Lead Magnet (107 Questions), Kit Newsletter, Podcast, Referral, Talk / Event, Google, Press / Magazine, Other. If it is not clear, pass null (the raw answer is kept in the note). Escape single quotes in every value by doubling them.

Cancelled booking: find the contact by email and log it, without touching the deal stage:
```
insert into touches (contact_id, occurred_on, channel, direction, summary, source_ref, created_by)
select id, current_date, 'email', 'in', 'Cancelled the discovery session booked for <date>', 'gmail:<message id>', 'logger'
from contacts where email = lower('<email>') and not exists (select 1 from touches where source_ref = 'gmail:<message id>');
update actions set due_on = current_date, title = 'Call cancelled: offer two new times'
where status = 'open' and contact_id = (select id from contacts where email = lower('<email>'));
```

### 3b. Log the booking in the calls log (every booking type, this feeds the dashboard)
Calendly's event id is the last part of the event URL in the email (".../scheduled_events/<id>"); if it is not in the email use the Gmail message id instead.
```
select private.log_call_booking('<invitee email>', '<discovery|sales>', '<ISO start time with offset>', 'calendly:<event id or gmail message id>', '<booked|cancelled>');
```
- New or rescheduled: status `booked`. A reschedule arrives with a new event id: log the new one as `booked` and, if the old event id is in the email, log the old one as `cancelled`.
- Cancelled: status `cancelled`.
- Making It Happen bookings: the contact will already exist from the discovery call, so do not call `log_lead`. Log a touch instead: `insert into touches (contact_id, occurred_on, channel, direction, summary, source_ref, created_by) select id, current_date, 'email', 'in', 'Booked Making It Happen sales call for <date time UK>', 'gmail:<message id>', 'logger' from contacts where email = lower('<email>') and not exists (select 1 from touches where source_ref = 'gmail:<message id>');`
- If `log_call_booking` raises "no contact", run `log_lead` (discovery_booked) first, then retry.

Airtable is now a frozen backup: do not write to it.

## 4. Create the Drive folder (new discovery bookings only, only if it doesn't already exist)
Search Drive (search_files, connector 04e9ba0e-2617-42ef-ae1a-45896d238f63) for a folder titled "YYYYMMDD FirstName LastName" (booked call date, not today) with parentId '1ba_mqJkb95u7l8aI2UMcGN4cGkuc1MF3' (Systems/03 Sale/02 Sales Call/). If none exists, create_file with mimeType application/vnd.google-apps.folder, that title, and that parentId. For a reschedule, leave an existing folder as it is.

## 5. Report
Summarise briefly: emails found, bookings logged (name, call time, Supabase contact id), reschedules, cancellations, Drive folders created, and anything skipped as already logged. If nothing was found, say so in one line.

## Notes
- A discovery call can turn into a sales call on the day (Neil shares price and the full approach). The booking is still logged as discovery here; Neil flags the change with `/call-done` afterwards.
- Don't mark emails as read or otherwise modify the Gmail thread. Dedupe is the source_ref on the touch and the Drive existence check.
- Never send anything.