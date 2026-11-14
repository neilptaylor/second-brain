// Weekly backup of every CRM table to Google Drive (Claude Outputs/CRM Backups), keeps the last 12.
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { connect } from './db.mjs';

const DIR = path.join(process.env.HOME, 'Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/My Drive/Mega Claude Cowork/Claude Outputs/CRM Backups');
const db = await connect();
const tables = (await db.query(`select table_name from information_schema.tables where table_schema = 'public' and table_type = 'BASE TABLE' order by 1`)).rows.map(r => r.table_name);
const dump = { taken_at: new Date().toISOString(), project: 'qzyriepsoxfcnziydobk', tables: {} };
for (const t of tables) dump.tables[t] = (await db.query(`select * from public."${t}"`)).rows;
await db.end();
fs.mkdirSync(DIR, { recursive: true });
const file = path.join(DIR, `mmom-crm-${dump.taken_at.slice(0, 10)}.json.gz`);
fs.writeFileSync(file, zlib.gzipSync(JSON.stringify(dump)));
const old = fs.readdirSync(DIR).filter(f => /^mmom-crm-.*\.json\.gz$/.test(f)).sort().slice(0, -12);
for (const f of old) fs.unlinkSync(path.join(DIR, f));
console.log(`Backed up ${tables.length} tables, ${Object.values(dump.tables).reduce((n, r) => n + r.length, 0)} rows to ${file}`);
