---
name: VukFinance
description: "Neil's Vuk Jankovic invoice routine. Reads the PayPal emails from service@paypal.co.uk (\"Invoice from Vuk Jankovic\" when unpaid, \"You've paid Vuk Jankovic for invoice\" when paid), downloads each invoice PDF into the Vuk Drive folder, keeps the Vuk Finance Tracker up to date (unpaid and paid), and once an invoice is paid forwards the PDF to Xero and marks the edit Paid in the CRM dashboard's Editor pipeline. Use when Neil says '/VukFinance', 'log Vuk's invoices', 'update the Vuk tracker', 'I've paid Vuk', or 'mark Vuk's edits paid'."
---

<!-- v1.1 — 2026-12-01: first live run (INV22, INV24 to INV29). Unpaid invoices are now logged too (Status Unpaid, PDF saved), the Xero forward is done by Claude on payment (Neil authorised it durably), PDF download procedure written from what worked, total formula note, dashboard mapping notes. -->
<!-- v1.0 — 2026-12-01: created. -->

# VukFinance

Vuk Jankovic is the editor. This skill closes the loop on his invoices: email, PDF, tracker, Xero, dashboard.

## Fixed locations

| What | Where |
|---|---|
| Drive folder for PDFs | https://drive.google.com/drive/folders/1Xw9JuL3uPYVbtY-V8dqIYCQrybEsrzbV (folder id `1Xw9JuL3uPYVbtY-V8dqIYCQrybEsrzbV`, shared drive) |
| Tracker | Vuk Finance Tracker, sheet id `1Zaq2z72t8-SmRNi5iPJFWAu-GoQ-8-lRhoPyJkWyMvA`, tab `Overall Call Sheet & Finance Tracker` |
| CRM | Supabase project `qzyriepsoxfcnziydobk`, table `edits` (the dashboard's Editor pipeline) |
| Xero bills inbox | `bills.ow35qj.12sqjyiv0902nzk1@xerofiles.com` (dots matter, copy it from a sent mail if in doubt) |
| Rate card | `20260325 Vuk Rate Card Agreement.docx` in the Drive folder |

Tracker columns, header on row 3, data from row 4: A Date (invoice issue date, `24 October`), B Invoice # (`INV24`), C Invoice link to doc (the PDF filename, plain text), D Session / description (`Maggie Taylor S2`), E Amount (number, GBP), F Status (`Paid` or `Unpaid`), G Date (the day Neil paid, `17 Nov`, blank while unpaid), H In Xero (`Y` or blank).

Rows stay in invoice-number order. If a missing number turns up (INV22 did), rewrite the rows below it down one place instead of appending out of order.

**The total.** E35 is the total row. It must read `=SUMIF(F4:F34,"Paid",E4:E34)` so unpaid rows do not inflate it (it was `=SUM(E4:E24)` until 1 Dec 2026, which silently ignores new rows). If data would run past row 34, move TOTAL down first. Read E35 back after every write and check it equals the old total plus the newly paid amounts. Quote any outstanding (unpaid) amount separately in the report.

## Step 1: Find the invoices

1. Gmail: `from:service@paypal.co.uk "Vuk Jankovic"`. Three kinds of mail matter:
   - `Invoice from Vuk Jankovic (INVnn Name Sx)` and `Vuk Jankovic has updated your invoice`: an invoice exists, usually unpaid. Reminders (`Reminder from Vuk Jankovic`) are the same invoice.
   - `You've paid Vuk Jankovic for invoice INVnn Name Sx`: paid. The body gives amount, "Transaction date" (the day Neil paid) and a "View your invoice" link.
   Ignore Abhishek Pawar and Mahatta Media, they are not Vuk.
2. Read tracker column B. Match on INV number only, never on description. An INV in Gmail that is not in the tracker needs a row. An INV in the tracker as `Unpaid` that now has a "You've paid" email needs upgrading to Paid (Step 4).
3. List any gaps in the numbering (INV09 never appeared) and say so. Do not invent them.
4. The invoice link in a "You've paid" or "Invoice from" email has the form `https://www.paypal.com/invoice/payerView/details/INV2-XXXX-XXXX-XXXX-XXXX`. Cut it at the `?` and use the bare URL. The page opens without a PayPal login.

## Step 2: View and download each PDF (Chrome)

1. Open the bare invoice URL in the Chrome tab. `get_page_text` gives invoice number, "Issued:" date (column A), the total, and "Paid" or an amount due.
2. Click "Download invoice" (top left of the invoice card, about x 162 y 123 on a 1568 px wide frame), wait two seconds, then click the black "Download" button in the dialog (about x 782 y 596). Leave "Remove QR Code" ticked. The file lands in `~/Downloads` as `Invoice - INVnn Name Sx.pdf`, with ` (1)` added if a copy is already there.
3. Copy the new file into the scratchpad folder under its clean name `Invoice - INVnn Name Sx.pdf`. If the copy fails with "Operation not permitted" use `cat source > target`. Run `pdftotext` on it and confirm the invoice number, amount and `PAID` (or the amount due for an unpaid one) match the email.
4. Paid invoices must show PAID. If a "paid" email arrives but the PDF still shows an amount due, say so and stop for that invoice.

## Step 3: Save to Drive

`create_file` with `parentId` `1Xw9JuL3uPYVbtY-V8dqIYCQrybEsrzbV`, `contentMimeType` `application/pdf`, `disableConversionToGoogleType` true, and `base64Content` set to the file reference `sha256:<hex>:<absolute path>` (get the hex with `shasum -a 256`). Search the folder first so nothing is saved twice. Never delete or overwrite anything there.

When an invoice that was saved while unpaid is later paid, save the PAID version as a new file named `Invoice - INVnn Name Sx PAID.pdf` and point tracker column C at it. The unpaid file stays.

## Step 4: Tracker

- **New unpaid invoice:** add the row with F `Unpaid`, G and H blank, PDF saved. No Xero, no dashboard change. Neil may not have paid yet and Xero wants the paid copy.
- **New paid invoice:** add the row with F `Paid`, G the transaction date from the email, H blank until Step 5.
- **Upgrading Unpaid to Paid:** set F `Paid`, G the transaction date, C the PAID filename.
Write with `update_values`, then read the range back. If a date turns into a different format, fix it so it matches the rows above.

## Step 5: Xero (paid invoices only)

Neil has authorised this step for every paid invoice, so do it without asking. First check Gmail `in:sent to:xerofiles.com` for the INV number or filename in an attachment, so nothing goes twice (Neil often forwards some himself). For each paid invoice not yet sent, send one email from the Gmail connector to the Xero address with the PAID PDF attached (`send_message`, attachment `content` as a `sha256:<hex>:<path>` file reference). Several invoices can go in one email. Subject: the invoice numbers and name, for example `INV28 and INV29 Jodie Taylor`. Body: one line with the numbers, descriptions, amounts and paid date. Then set column H to `Y` and, in Step 6, `payment_status` to `logged_in_xero`.

## Step 6: Dashboard (paid invoices only)

1. Find the edit from the description. `INV24 Maggie Taylor S2` is family `Taylor`, who `Maggie`, `2hr Parent`, `session_number` 2. `INV27 Henry Sturgess Ch1` is family `Sturgess`, who `Henry & Old Man`. A Jodie chapter is `Jodie & Dad` or `Jodie & Mum`. A Wrap Up is who `Family`, `1hr Wrap Up`.
   ```sql
   select e.id, p.family_name, e.who, e.session_type, e.session_number, e.status, e.payment_status, e.budget_text
   from edits e join projects p on p.id = e.project_id
   left join editors ed on ed.id = e.editor_id
   where p.family_name = 'Taylor' and ed.name = 'Vuk' and e.who ilike 'Maggie%';
   ```
2. One clear match: `update edits set status = 'paid' where id = '...'` (the status list lives in `field_options`, `paid` reads "Paid" on the dashboard). If it already reads `paid`, leave it and say so.
3. If the invoice is for a Jodie-style pair of chapters and the invoice does not say which edit it is, set both rows when both invoices are paid, otherwise ask Neil.
4. When the PDF has gone to Xero, set `payment_status = 'logged_in_xero'` on that row (the list is `wip`, `pending_invoice`, `pending_payment`, `paid`, `logged_in_xero`).
5. Compare the invoice amount with `budget_text` / `budget_pence`. If they differ, flag it. Never change the budget. (INV25 Maggie S3 was £90 against a £95 budget on 1 Dec 2026.)
6. No match or several: name the candidates and ask. Never touch an edit for an unpaid invoice.

## Step 7: Report

A short table: invoice, amount, status, in Drive, tracker row, Xero, dashboard. Then one line on the new tracker total and the outstanding unpaid amount. Then only the exceptions: gaps, budget mismatches, anything that did not match. No recap of the steps.

## Rules

- British English, pounds, no em dashes.
- Every figure comes from the email or PDF in front of you.
- This skill never pays anything. Neil pays in PayPal himself. Sending the PDF to Xero is the only outbound email, and only to the Xero address.
