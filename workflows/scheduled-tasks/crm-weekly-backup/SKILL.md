---
name: crm-weekly-backup
description: Sunday 6pm: back up every Supabase CRM table to Drive (Claude Outputs/CRM Backups), keeping the last 12.
---

Run exactly one command with the Bash tool, then stop. Do not read files, do not use any other tool.

cd "/Users/neiltayloradmin/my second brain/workflows/crm-backup" && node backup.mjs

If it prints "Backed up ... rows to ...", reply with that one line and nothing else.
If it fails, reply with the error in one line and run:
osascript -e 'display notification "CRM backup failed, see the task run" with title "CRM backup" sound name "Glass"'

What it does: reads the Supabase database password from the Mac Keychain item "mmom-supabase-db" (never print it), exports every table in the MMOM CRM (project qzyriepsoxfcnziydobk) as gzipped JSON to Google Drive "Mega Claude Cowork/Claude Outputs/CRM Backups/", and deletes all but the 12 newest backups. It also keeps the free Supabase project from pausing for inactivity.