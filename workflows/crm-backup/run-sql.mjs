// Runs a .sql file against the CRM (used once for the Airtable import). Usage: node run-sql.mjs <file.sql>
import fs from 'node:fs';
import { connect } from './db.mjs';
const db = await connect();
await db.query(fs.readFileSync(process.argv[2], 'utf8'));
const r = await db.query(`select (select count(*) from contacts) contacts, (select count(*) from deals) deals, (select count(*) from touches) touches, (select count(*) from actions) actions, (select count(*) from projects) projects, (select count(*) from edits) edits, (select count(*) from actions where trello_card_id is not null) linked`);
console.log(r.rows[0]);
await db.end();
