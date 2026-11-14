---
name: weekly-sales-tracker
description: Monday 8am: one-page sales tracker (three actions, pipeline, funnel, cash, referrals owed) from Airtable and Xero, read-only.
---

You are producing Neil Taylor's weekly sales tracker for Me & My Old Man (MMOM).

PURPOSE
Neil's natural tendency is to strategise and ideate. This tracker exists to pull him the other way: toward selling, converting leads, and collecting cash. Every line must point at a named person or a number, not an idea. If you catch yourself writing strategy suggestions, delete them.

CONSTRAINTS
- The Supabase CRM and Xero are READ-ONLY for this task. Never create, edit, or delete records. Never move money. Airtable is a frozen backup since 14 Nov 2026: do not use it.
- Plain English, British, no jargon, no em dashes (use commas, full stops, or parentheses).
- Never use: preserve, legacy, heirloom, keepsake, treasure, process (say experience), achieved, optimised, leveraged.

SETUP
1. Neil's Drive folder is at "/Users/neiltayloradmin/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/My Drive/Mega Claude Cowork". Read and write it directly. Relative paths below are inside it.

DATA
A. Supabase CRM (connector, execute_sql on project qzyriepsoxfcnziydobk, SELECT only).
   - Pipeline: deals not won, lost, closed or lapsed, joined to contacts (first_name, last_name, temperature, priority) and to the open action (due_on, title): `select c.first_name, c.last_name, d.stage, c.temperature, c.priority, d.price_quoted, a.title, a.due_on from deals d join contacts c on c.id = d.contact_id left join actions a on a.contact_id = c.id and a.status = 'open' where d.stage not in ('won','lost','closed','lapsed') and c.contact_type = 'lead' order by a.due_on nulls last`.
   - Funnel movement, this week against last week (Monday to Sunday): new lead contacts (contacts.created_at), touches out and in (touches.occurred_on, direction), discovery calls (deals.discovery_on), sales calls (deals.sales_call_on), won (deals.won_on) and lost (deals.lost_on).
   - Referrals owed: projects whose status is delivered or whose edits are all complete. Check the referral ask in Gmail (search the family name with "refer") rather than a field, and list the ones with no ask sent.
B. Xero connector: get_cash_position (cash balance, owed to us); get_aged_receivables (anything overdue: who, amount, days overdue).

OUTPUT: one page, saved to Claude Outputs/Sales Tracker/MMOM_Weekly-Sales-Tracker_[YYYY-MM-DD]_v1.md (date = the Monday it runs). Create the folder if needed. Increment version if the file exists. Never overwrite.

FORMAT
1. "This week's three sales actions": exactly three, each a named person and a concrete action (call, send proposal, chase invoice, ask for referral). Ranked by money-closeness. For any chaser, say the hustle skill can draft it (don't draft unprompted).
2. "Pipeline right now": small table of active prospects: name, stage, temp/priority, price quoted, next action and date. Bold anyone whose Next Action Date has passed, with days overdue.
3. "Funnel movement": week-over-week from the Supabase counts above, one sentence of commentary. If nothing moved into Contacted or Engaged, say plainly: the top of the funnel got no attention last week.
4. "Cash": two lines: cash in bank, anything overdue to collect (name, amount, days).
5. "Referrals owed": completed or near-complete families where the referral hasn't been asked for.
6. "The zone line": ONE closing sentence naming the single conversion action that matters most this week. Any strategy idea goes under "Park it" at the very bottom.

Finish with the file path and a two-line summary: the three actions, nothing else.