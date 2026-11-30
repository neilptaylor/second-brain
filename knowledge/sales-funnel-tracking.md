# Sales funnel tracking

How discovery calls, sales calls and wins are counted, where the numbers live, and what Neil does after a call. Built 30 Nov 2026. Replaces the Sales Conversion tab of the Lead Gen sheet (`1hlBVSI4k-sZdJW3Y_KgSzD4yuraPl07zUv4dO3Y7tcs`), which is now frozen.

## Definitions (Neil, 30 Nov 2026)

- **Discovery call:** the first chat. Booked on "Family Story Discovery Session" (20 or 30 min) or "Family Story Chat · Friends & Warm Intros".
- **Sales call:** any call where Neil shares price and the full approach. Usually booked on "Family Story 'Making It Happen' Session" (30 or 45 min). A discovery call that turns into one on the day is logged as `discovery_sales` and counts in both.
- **Won:** the date the first deposit is collected (first paid invoice of £500 or more). A yes with no deposit is "Agreed, awaiting deposit" (`deals.agreed_on`). It shows on the dashboard but is not counted. Reason: a yes can still fall through, and counting it would flatter the conversion rate.
- **Conversion since 1 Sep 2026:** of the deals with a discovery call held since 1 Sep, the share now won. Same for sales calls. Counted per family (deal), not per call, so three sales calls with one family count once.

## Where it lives

- **Supabase `calls`**: one row per prospect call. Type, status (booked, held, cancelled, no_show), date, outcome, next step, Fathom link. A trigger keeps `deals.discovery_on` and `sales_call_on` in step.
- **`private.sales_kpis()`**: every number on the dashboard's Sales funnel row and monthly chart.
- **Dashboard:** https://mmom-crm.meandmyoldman.workers.dev. Since 30 Nov 2026 the top row is the numbers that run the business: Cash in bank (newest `weekly_snapshots` row, Xero or Neil's bank screenshots), Cash in this month, Owed, Live leads, Show rate (calls since 1 Sep held out of held, no-show and cancelled), Close rate (sales call to deposit) and Average sale (won this year with a value). The Sales funnel section sits under it, then one Funnel (Awareness, Consideration, Intent over 28 days, then Subscriber to sale, bars to scale). Double-click any number to open the rows behind it, read live from `calls`, `deals`, `payments`, `invoices`, `weekly_snapshots` and `contacts`.

## The flow

| When | What happens | Who |
|---|---|---|
| A call is booked in Calendly | `discovery-session-crm-logger` logs it as a booked call (discovery or sales), creates or updates the lead, and makes the Sales Call Drive folder | Automatic, daily |
| Neil comes off a call | He types `/call-done [name] [outcome] [next step]`, for example `/call-done Dedman sales, proposal, deck Thursday` | Neil, ten seconds |
| Straight after | `call-done` marks the call held and moves the deal. It files the Fathom summary and transcript, then sets the follow-up through hustle: Trello card, Supabase action, Gmail draft and follow-up, booking link | Claude |
| Fathom recaps | `fathom-transcript-filer` marks any recorded call held (`private.mark_call_held`) even with no `/call-done`. Calls past their time with no recording and no `/call-done` (in-person, phone) show on the dashboard as "Waiting for /call-done" (`private.calls_awaiting_outcome`), and hustle asks about them | Automatic |
| Sunday 5pm | `xero-weekly-pull` copies payments and stamps Won on any deal whose deposit has landed (`private.stamp_won_from_payments`) | Automatic |
| Any time | The dashboard reads it all live. Refresh the page | Neil |
| Monthly | Look at the Sales funnel row and the month chart. Ask Claude for anything deeper | Neil |

Outcomes for `/call-done`: `sales_call_booked`, `proposal_sent`, `thinking`, `agreed`, `won`, `lost`, `nurture`.

## Pulling the data with a plain question

Ask Claude in Claude Code. These are the queries behind the common questions (Supabase project `qzyriepsoxfcnziydobk`):

- "Show my calls since September":
  `select c.held_on, c.call_type, ct.first_name, ct.last_name, c.outcome from calls c join contacts ct on ct.id = c.contact_id where c.status = 'held' and c.held_on >= '2026-09-01' order by c.held_on;`
- "Who's had a discovery call but no sales call?":
  `select ct.first_name, ct.last_name, d.stage, d.discovery_on from deals d join contacts ct on ct.id = d.contact_id where d.discovery_on is not null and d.sales_call_on is null and d.stage not in ('lost','lapsed','closed','won');`
- "What are my conversion numbers?": `select private.sales_kpis();`
- "Days from discovery to deposit":
  `select ct.last_name, d.discovery_on, d.won_on, d.won_on - d.discovery_on days from deals d join contacts ct on ct.id = d.contact_id where d.won_on >= '2026-01-01' and d.discovery_on is not null order by d.won_on;`

## Backfill notes (30 Nov 2026)

- History up to August comes from the Sales Conversion sheet. Where the sheet's Fathom column had a second-call date, it is used. Otherwise the sales call is held with no date: it counts in the all-time view but not in any month.
- From 31 Aug onwards, call dates come from Calendly bookings checked against Fathom recordings.
- Corrected on the way: Gomes discovery 16 Oct (was 6 Nov), Ritchie discovery 30 Oct and sales call 2 Nov (the sheet had the booking date, 20 Oct).
- Lorna and Stuart Walker share one discovery call (27 Nov), logged against Lorna's deal.
- Making It Happen calls that never happened (Neil, 30 Nov): Gem Catlin 21 Sep (no_show, ghosted), Rachel Eeckelaers 10 Nov (cancelled). Raf Gomes: sales calls 6 and 10 Nov; the 13 Nov call is not counted.
- The 15 Oct 20min discovery booking was the Normans' wrap up, so it is not counted.
- Discovery calls are the 30min and 20min Discovery Sessions and the Friends & Warm Intros chat (Neil). One-off Calendly events ("Life Stories | Lorna & Stuart Walker") aren't caught by the booking logger. `/call-done` or the Fathom filer logs them once they're held.
- Owain Walbyoff's discovery: 4 Dec, in person, London, 12 noon UK. Tom Dedman's sales call: 30 Nov (time not given).
