---
name: xero-weekly-pull
description: Sunday 5pm: copy Xero invoices, payments and cash position into the Supabase CRM Money tables for the weekly dashboard. Read-only on Xero.
---

You are copying Me & My Old Man's Xero figures into the Supabase CRM once a week, so the weekly dashboard can show cash. No user interaction, do not ask questions. Xero is READ-ONLY: never create, edit or approve anything in Xero, never move money. Never use Zapier.

Tools: the Xero connector (load with ToolSearch: get_invoices, get_cash_position, get_aged_receivables) and the Supabase connector (execute_sql on project qzyriepsoxfcnziydobk; never apply_migration).

1. Xero get_invoices: sales invoices (type ACCREC) dated from 1 January of the current year, plus any still unpaid from earlier. For each: InvoiceID, InvoiceNumber, Contact name and email, Date, DueDate, Total, AmountPaid, Status, and the payments on it (PaymentID, Date, Amount) if returned.
2. Upsert each invoice into Supabase `invoices` on `xero_invoice_id` (amounts in pence, integers): number, issued_on, due_on, total_pence, amount_paid_pence, status. Set `contact_id` only when the Xero contact email matches `contacts.email` or `other_emails` exactly; otherwise leave it null. Set `project_id` only when the contact's surname matches a `projects.family_name` exactly. Use `insert ... on conflict (xero_invoice_id) do update set ...`. Escape single quotes by doubling them.
3. Insert each payment into `payments` on `xero_payment_id` (`on conflict do nothing`), linked to its invoice row.
4. Xero get_cash_position: cash in bank. Then upsert one `weekly_snapshots` row for this week's Monday (`week_start` = Monday of the current week): `cash_in_bank_pence`, `cash_collected_pence` (sum of payments dated Monday to today), and `discovery_calls`, `sales_calls`, `won`, `lost` counted from `deals` (discovery_on, sales_call_on, won_on, lost_on within the week). Put anything else useful in `extra` as JSON: owed_to_us_pence, overdue (list of invoice number, contact, amount, days overdue) from get_aged_receivables.
5. Reply with three lines, British English, no em dashes: invoices upserted, payments added, cash in bank. Note that Revolut link payments only show once reconciled in Xero, so cash collected can lag.