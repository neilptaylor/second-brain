// Shared connection for the MMOM Supabase CRM. The database password never sits in a file:
// it is read from the macOS Keychain item "mmom-supabase-db", which Neil adds himself.
import { execFileSync } from 'node:child_process';
import pg from 'pg';

const REF = 'qzyriepsoxfcnziydobk';
const HOSTS = ['aws-1-eu-west-2.pooler.supabase.com', 'aws-0-eu-west-2.pooler.supabase.com'];

export async function connect() {
  const password = execFileSync('security', ['find-generic-password', '-s', 'mmom-supabase-db', '-w'], { encoding: 'utf8' }).trim();
  let lastErr;
  for (const host of HOSTS) {
    const client = new pg.Client({ host, port: 5432, user: `postgres.${REF}`, database: 'postgres', password, ssl: { rejectUnauthorized: false } });
    try { await client.connect(); return client; } catch (e) { lastErr = e; }
  }
  throw lastErr;
}
