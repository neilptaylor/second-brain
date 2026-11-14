---
name: lead-source-sync
description: Monthly (1st): rewrite the per-lead Lead Source list in the Lead Gen sheet from the Supabase CRM; totals and by-source funnel recalculate by formula
---

Sync Neil Taylor's (Me & My Old Man) per-lead list from the Supabase CRM to the "Lead Source" tab of Google Sheet 1hlBVSI4k-sZdJW3Y_KgSzD4yuraPl07zUv4dO3Y7tcs. Use the Supabase connector (execute_sql on project qzyriepsoxfcnziydobk, read-only, never apply_migration) and the Google Sheets connector. Never use Zapier. Airtable is a frozen backup since 14 Nov 2026: do not read or write it.

1. Run this one query:
select c.last_name, c.first_name, to_char(c.created_at, 'DD/MM/YY') as date, coalesce(c.lead_source, 'Source not yet set') as lead_source, c.knows_me, c.referred_by,
  case when coalesce(d.discovery_call, false) then 1 else 0 end as discovery,
  case when coalesce(d.sales_call, false) then 1 else 0 end as sales,
  case when d.stage = 'won' then '1'
       when not coalesce(d.discovery_call, false) then ''
       when d.stage in ('lost','closed','lapsed') then '0'
       else 'open' end as won_lost
from contacts c
left join lateral (select * from deals where contact_id = c.id order by created_at desc limit 1) d on true
where c.contact_type = 'lead' and (c.lead_source is not null or coalesce(d.discovery_call, false))
order by c.created_at;
(Client family and test contacts are excluded by contact_type.)
2. One row per result, numbered 1..n: Number, Date, Last Name, First Name, Lead Source, Knows Me, Referred By, Discovery Call (1/0), Sales Call (1/0), Won/Lost.
3. Clear 'Lead Source'!A4:J1000 values, then write the rows from A4. Do not touch rows 1 to 3, or columns K to V: they hold headers, totals and the by-source formulas that recalculate from the rows. If a Lead Source value appears that is not listed in O3:O17, mention it in the summary. Set M1 to "Last sync: DD/MM/YYYY".
4. Finish with two lines in British English, no em dashes: new leads since the last sync by source, and the names of anyone with a discovery call but "Source not yet set".