"""Clean the Airtable Full CRM and Editor Pipeline exports into Supabase-ready rows.

Usage (from this folder):  python3 -I clean_airtable.py
Reads  data/raw/airtable_full_crm.json, data/raw/airtable_editor_pipeline.json
       data/raw/kit_subscribers.json (optional, added by the Kit pull)
Writes data/*.csv, data/review.md and data/02_import.sql

IDs are uuid5 from the Airtable record id, so a re-run produces the same ids and the
import can be run again safely (every insert is ON CONFLICT DO NOTHING / UPDATE).
"""
import csv, json, re, uuid, collections, os
from datetime import date, timedelta

TODAY = date(2026, 11, 14)
NS = uuid.UUID("6f1c2a52-6d4d-4e0b-9a59-6d6d6f6d0001")
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "data", "raw")
OUT = os.path.join(HERE, "data")

def uid(*parts):
    return str(uuid.uuid5(NS, "|".join(parts)))

# ---------------------------------------------------------------- Full CRM
F = dict(
    last="fldXw4FwKXgoqydqW", first="fld0VQIeWc8V3BBKm", modified="fldjwsCMaPoDl7JZs",
    status="fld3MSSKTM73LOCXY", email="fldx2HNmBbCFg5zyU", phone="fldMxrQYaIuNYHNlG",
    tag="fldiUXRktA5yLnKba", parent_child="fldb7LLH0PXqbPo4E", notes2="fld3wl956E80OSGcd",
    created="fldVoSDQ9wwbMrqF3", next_action_date="fld3LAYeeoYQq6sgb", last_action="fld3QpJ7HE9DphNEU",
    last_action_date="fldfvJnxKCLUiabxY", next_action="fldkZY3qa5oZbTqPt", sales_stage="fldEWEmWHzkORRXnc",
    notes="fldlmgIoTnkR0Hxyx", price="fldly9M0evog1qFrU", parents_kids="fldrtkqaFeTxa2VB3",
    referral_status="fldhQxuJNqiTFxkt1", temp="fldqSA7Xkn7fM9HLO", priority="fldjgVJ1YUbdgNfWU",
    families="fldJKBcpi5M8ttUXf", situation="fldBZWqCC1CHsGsui", channel="fldFcRAX03ND7m3Xr",
    next_line="fldsrh8DFbsW7ijui", followup="fldBDvvaCqg3bN4J1", source="fldWHWAZfX1S7Ga8b",
    knows_me="fldysvMZ9SxvKQTPg", discovery="fldZsZog4AojVq4Gp", sales_call="fldJN2rVcM1V1GXc1",
    won="fldDkXfkfsu6HBXnn", referred_by="fldSt0HrVXstHwQDC", contact_type="fldIG9OYbYQnNeP8o",
)

# First and last names known to be swapped in Airtable (checked against email, editor pipeline and scratch files).
KNOWN_SWAPS = {("slattery", "martin"), ("gomes", "raf"), ("gregory", "brittany")}

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"^[0-9 +()-]{7,}$")
REL_WORDS = {"sister", "brother", "mum", "dad", "mother", "father", "son", "daughter", "wife", "husband", "family"}
LIVE = {"contacted", "engaged", "in_discussion", "discovery", "sales_call", "proposal"}
CHANNEL = {"WhatsApp": "whatsapp", "Email": "email", "LinkedIn": "linkedin", "Call": "call"}


def val(rec, key):
    v = rec["cellValuesByFieldId"].get(F[key])
    if isinstance(v, dict):
        return (v.get("name") or "").strip() or None
    if isinstance(v, list):
        return [(i["name"] if isinstance(i, dict) else i).strip() for i in v]
    if isinstance(v, str):
        v = v.strip()
        return v or None
    return v


def clean_name(s):
    if not s:
        return None
    s = re.sub(r"\s+", " ", s).strip()
    if s.islower() or s.isupper():
        s = " ".join(w.capitalize() for w in s.split(" "))
    return s or None


def norm_row(rec):
    flags = []
    first, last = clean_name(val(rec, "first")), clean_name(val(rec, "last"))
    emails = [e.lower().strip(".") for e in EMAIL_RE.findall(val(rec, "email") or "")]
    phone = val(rec, "phone")
    status = val(rec, "status")
    if status and PHONE_RE.match(status):          # phone numbers typed into Lead Status
        phone = phone or status
        flags.append("phone was in Lead Status")
        status = None
    status = {"los": "Lost", "Won recent": "Won - Recent", "": None}.get(status, status)
    pc = val(rec, "parent_child")
    if pc:
        pc = pc.strip()
        if "@" in pc:
            emails.append(pc.lower()); flags.append("email was in Parent/Child"); pc = None
        elif pc == "Pare":
            pc = "Parent"
    # Swaps
    if first and last and (first.lower(), last.lower()) in KNOWN_SWAPS:
        first, last = last, first
        flags.append("first and last names swapped back")
    elif first and last and emails:
        local = emails[0].split("@")[0].lower()
        f, l = first.lower(), last.lower()
        if len(f) > 2 and len(l) > 2 and l in local and f in local and local.find(l) < local.find(f) and local.startswith(l):
            flags.append(f"names may be swapped (email {local})")
    if first and not last and " " in first:
        first, last = first.split(" ", 1)
        flags.append("full name was in First Name")
    if last and last.lower() in REL_WORDS:
        flags.append(f"last name is a relationship word ({last})")
    if not emails:
        flags.append("no email")
    ct = {"Client family": "client_family", "Test": "test"}.get(val(rec, "contact_type"), "lead")
    dates = [d for d in (val(rec, "next_action_date"), val(rec, "next_action"), val(rec, "followup")) if d]
    if len(set(dates)) > 1:
        flags.append("next action dates clashed: " + ", ".join(sorted(set(dates))) + " (latest kept)")
    notes = []
    for k in ("notes", "notes2"):
        n = val(rec, k)
        if n and n not in notes:
            notes.append(n)
    return dict(
        airtable_id=rec["id"], first_name=first, last_name=last,
        email=emails[0] if emails else None, other_emails=emails[1:], phone=phone,
        contact_type=ct, is_dup_flag=val(rec, "contact_type") == "Duplicate",
        family_name=clean_name(val(rec, "families")), parent_child=pc, lead_status=status,
        temperature=val(rec, "temp"), priority=val(rec, "priority"), lead_source=val(rec, "source"),
        knows_me=val(rec, "knows_me"), referred_by=val(rec, "referred_by"), tags=val(rec, "tag") or [],
        notes="\n\n".join(notes) or None, created=val(rec, "created"), modified=val(rec, "modified") or "",
        next_date=max(dates) if dates else None, next_line=val(rec, "next_line"), channel=val(rec, "channel"),
        last_action=val(rec, "last_action"), last_action_date=val(rec, "last_action_date"),
        situation=val(rec, "situation"), sales_stage=val(rec, "sales_stage"), price=val(rec, "price"),
        discovery=bool(val(rec, "discovery")), sales_call=bool(val(rec, "sales_call")), won=bool(val(rec, "won")),
        flags=flags,
    )


def richness(r):
    return sum(1 for k, v in r.items() if v not in (None, [], "", False) and k not in ("flags", "airtable_id")), r["modified"]


def merge(rows):
    rows = sorted(rows, key=richness, reverse=True)
    base = dict(rows[0])
    base["airtable_ids"] = [r["airtable_id"] for r in rows]
    base["flags"] = list(base["flags"])
    for r in rows[1:]:
        for k, v in r.items():
            if k in ("airtable_id", "flags"):
                continue
            if base.get(k) in (None, [], "", False) and v not in (None, [], ""):
                base[k] = v
        base["tags"] = sorted(set(base["tags"]) | set(r["tags"]))
        base["other_emails"] = sorted((set(base["other_emails"]) | set(r["other_emails"]) | ({r["email"]} if r["email"] else set())) - {base["email"]})
        if r["notes"] and r["notes"] not in (base["notes"] or ""):
            base["notes"] = (base["notes"] + "\n\n" if base["notes"] else "") + r["notes"]
        for k in ("next_date", "last_action_date"):
            if r[k] and (not base[k] or r[k] > base[k]):
                base[k] = r[k]
                if k == "last_action_date":
                    base["last_action"] = r["last_action"]
        for k in ("discovery", "sales_call", "won"):
            base[k] = base[k] or r[k]
        base["flags"] += [f for f in r["flags"] if f not in base["flags"]]
    if len(rows) > 1:
        names = sorted({f"{r['first_name']} {r['last_name']}" for r in rows})
        base["flags"].append(f"merged {len(rows)} Airtable rows ({'; '.join(names)})")
    return base


def stage_for(c):
    s, ss, t = c["lead_status"] or "", c["sales_stage"] or "", c["temperature"] or ""
    if c["won"] or s in ("Won", "Won - Recent"):
        return "won"
    if s == "Lost":
        return "lost"
    if s in ("Completed", "Completed No Action"):
        return "closed"
    if "Lapsed" in ss or t == "Lapsed":
        return "lapsed"
    if c["sales_call"] or ss.startswith("Sales Call"):
        return "sales_call"
    if c["discovery"]:
        return "discovery"
    return {"Contacted": "contacted", "Engaged": "engaged", "In Discussion": "in_discussion"}.get(s, "new")


def build_contacts(records):
    rows = [norm_row(r) for r in records]
    # union-find on any shared email
    parent = list(range(len(rows)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    seen = {}
    for i, r in enumerate(rows):
        for e in ([r["email"]] if r["email"] else []) + r["other_emails"]:
            if e in seen:
                parent[find(i)] = find(seen[e])
            else:
                seen[e] = i
    groups = collections.defaultdict(list)
    for i, r in enumerate(rows):
        groups[find(i)].append(r)
    contacts = [merge(g) for g in groups.values()]
    # same name, no email on one side: flag only, never auto-merge
    by_name = collections.defaultdict(list)
    for c in contacts:
        if c["first_name"] and c["last_name"]:
            by_name[(c["first_name"].lower(), c["last_name"].lower())].append(c)
    for k, cs in by_name.items():
        if len(cs) > 1:
            for c in cs:
                c["flags"].append(f"another contact has the same name ({len(cs)} in all), check if same person")
    for c in contacts:
        c["id"] = uid("contact", sorted(c["airtable_ids"])[0])
        c["stage"] = stage_for(c)
    return contacts


# ---------------------------------------------------------------- Editor Pipeline
E = dict(family="fldfvHJsC7EILNfpr", who="fldvMQG55QBjefTeB", type="fldO9gjgDbql5WTxC", editor="fldb3hwVVXTrSJDe5",
         status="fldvpwgWDhllOGcFI", at="fld45cYDJmVOHqsUN", notes="fldXvqZ69gzIsTUok", onboarding="fldsktc2WaO7qUA40",
         budget="fldkwKKo5CMi5ARjw", payment="fldcX3odPQ8YCbT06")
EDITORS = {"Vuk": "Vuk", "Abhi": "Abhi", "Jodie": "Jody"}
EDIT_STATUS = {"TBC": "tbc", "To Schedule": "to_schedule", "To Record": "to_record", "To Brief": "to_brief",
               "To Edit": "to_edit", "To Feedback": "to_feedback", "COMPLETE": "complete"}
PAY = {"WIP": "wip", "Pending Invoice": "pending_invoice", "Pending Payment": "pending_payment", "Paid": "paid",
       "Logged in Xero": "logged_in_xero"}


def ev(rec, key):
    v = rec["cellValuesByFieldId"].get(E[key])
    if isinstance(v, dict):
        return (v.get("name") or "").strip() or None
    return v.strip() if isinstance(v, str) else v


def build_edits(records):
    projects, edits, flags = {}, [], []
    for r in records:
        fam = clean_name(ev(r, "family"))
        pid = uid("project", fam.lower())
        projects.setdefault(fam, dict(id=pid, family_name=fam, started_on=r["createdTime"][:10]))
        projects[fam]["started_on"] = min(projects[fam]["started_on"], r["createdTime"][:10])
        stype, notes = ev(r, "type"), ev(r, "notes")
        m = re.search(r"\bS(\d)\b", stype or "") or re.search(r"^S(\d)\b", notes or "")
        budget = ev(r, "budget")
        pence = None
        if budget:
            mm = re.search(r"(\d+(?:\.\d{1,2})?)", budget.replace(",", ""))
            pence = int(round(float(mm.group(1)) * 100)) if mm else None
        ed = ev(r, "editor")
        edits.append(dict(
            id=uid("edit", r["id"]), airtable_id=r["id"], project_id=pid, family=fam,
            editor=EDITORS.get(ed), who=clean_name(ev(r, "who")), session_type=stype,
            session_number=int(m.group(1)) if m else None, status=EDIT_STATUS.get(ev(r, "status"), "tbc"),
            session_at=ev(r, "at"), budget_pence=pence, budget_text=budget,
            payment_status=PAY.get(ev(r, "payment")), onboarding=ev(r, "onboarding"), notes=notes))
        if ed == "Jodie":
            pass  # Airtable spells the editor "Jodie"; the brief and editor-contacts say Jody.
    key = collections.Counter((e["family"], e["who"], e["session_type"], e["session_number"]) for e in edits)
    for k, n in key.items():
        if n > 1:
            flags.append(f"Editor Pipeline: {n} rows for {k}, check for a duplicate")
    return list(projects.values()), edits, flags


# ---------------------------------------------------------------- SQL output
def q(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, list):
        return "array[" + ",".join(q(x) for x in v) + "]::text[]" if v else "'{}'"
    return "'" + str(v).replace("'", "''") + "'"


def insert(table, rows, cols, conflict="(id) do nothing"):
    if not rows:
        return ""
    out = [f"insert into {table} ({', '.join(cols)}) values"]
    out.append(",\n".join("(" + ", ".join(q(r[c]) for c in cols) + ")" for r in rows))
    return "\n".join(out) + f"\non conflict {conflict};\n\n"


def main():
    crm = json.load(open(os.path.join(RAW, "airtable_full_crm.json")))["records"]
    ep = json.load(open(os.path.join(RAW, "airtable_editor_pipeline.json")))["records"]
    contacts = build_contacts(crm)
    projects, edits, edit_flags = build_edits(ep)

    # Kit match (optional file written by the Kit pull)
    kit_path = os.path.join(RAW, "kit_subscribers.json")
    kit_unmatched = []
    if os.path.exists(kit_path):
        kit = json.load(open(kit_path))
        by_email = {}
        for c in contacts:
            for e in ([c["email"]] if c["email"] else []) + c["other_emails"]:
                by_email[e] = c
        for s in kit:
            c = by_email.get(s["email"].lower())
            if c:
                c["kit_subscriber_id"], c["kit_state"], c["kit_tags"] = s["id"], s.get("state"), sorted(s.get("tags", []))
            else:
                kit_unmatched.append(s)
        client_tags = {"Seg: Past Clients", "Seg: In Progress"}
        for s in kit_unmatched:  # Kit subscribers not in Airtable become contacts too, so the list is whole
            ct = "client_family" if client_tags & set(s.get("tags", [])) else "lead"
            contacts.append(dict(
                id=uid("contact", "kit", str(s["id"])), first_name=clean_name(s.get("first_name")), last_name=None,
                email=s["email"].lower(), other_emails=[], phone=None, contact_type=ct, family_name=None,
                parent_child=None, lead_status="New", temperature=None, priority=None, lead_source="Kit Newsletter",
                knows_me=None, referred_by=None, tags=[], notes=None, kit_subscriber_id=s["id"], kit_state=s.get("state"),
                kit_tags=sorted(s.get("tags", [])), airtable_ids=[], stage="new", next_date=None, next_line=None,
                channel=None, last_action=None, last_action_date=None, situation=None, sales_stage=None, price=None,
                discovery=False, sales_call=False, won=False, flags=["in Kit, not in Airtable"], created=s.get("created_at")))
    test_re = re.compile(r"(@example\.com$|@meandmyoldman\.co\.uk$|@tayloradvisory\.org$|^neil\.p\.taylor1@|^tasp?@gmail\.com$|^test)")
    for c in contacts:
        if (c["email"] and test_re.search(c["email"])) or "test" in (c["first_name"] or "").lower():
            c["contact_type"] = "test"
            c["stage"] = "closed"
            c["flags"].append("marked test (Neil's own or a test address)")
    for c in contacts:
        c.setdefault("kit_subscriber_id", None); c.setdefault("kit_state", None); c.setdefault("kit_tags", [])
        c["needs_review"] = "; ".join(c["flags"]) or None
        c["created_at"] = (c.get("created") or TODAY.isoformat())[:10]

    # Deals: any lead who has moved past "new" or carries sales detail
    deals = []
    for c in contacts:
        if c["contact_type"] != "lead":
            continue
        if c["stage"] == "new" and not any((c["situation"], c["price"], c["sales_stage"], c["next_line"])):
            continue
        c["deal_id"] = uid("deal", c["id"])
        deals.append(dict(id=c["deal_id"], contact_id=c["id"], stage=c["stage"], situation=c["situation"],
                          sales_stage_old=c["sales_stage"], price_quoted=c["price"], discovery_call=c["discovery"],
                          sales_call=c["sales_call"]))

    # Touches: the last logged action per contact
    touches = [dict(id=uid("touch", c["id"], c["last_action_date"]), contact_id=c["id"], deal_id=c.get("deal_id"),
                    occurred_on=c["last_action_date"], channel=CHANNEL.get(c["channel"], "other"), direction="out",
                    summary=c["last_action"] or "(Airtable Last Action date, no text)", source_ref="airtable import",
                    created_by="airtable import")
               for c in contacts if c["last_action_date"]]

    # Actions: one open action per live lead, plus anyone with a dated next step in the last 30 days or later
    actions, stale = [], []
    cutoff = (TODAY - timedelta(days=30)).isoformat()
    for c in contacts:
        live = c["stage"] in LIVE
        recent = c["next_date"] and c["next_date"] >= cutoff and c["stage"] not in ("closed", "lost", "lapsed")
        parked = c["next_date"] and c["next_date"] >= TODAY.isoformat() and c["stage"] in ("lost", "lapsed")  # dated re-open
        if c["contact_type"] == "test" or not (live or recent or parked):
            continue
        due = c["next_date"] or TODAY.isoformat()
        title = (c["situation"] or c["stage"].replace("_", " ")) + (" · next step" if not c["next_line"] else "")
        if live and (not c["next_date"] or c["next_date"] < cutoff):
            stale.append(c)
            title = "review: stale, " + title
        actions.append(dict(id=uid("action", c["id"]), contact_id=c["id"], deal_id=c.get("deal_id"), due_on=due,
                            channel=CHANNEL.get(c["channel"]), title=title, draft=c["next_line"], status="open"))

    editors = [dict(id=uid("editor", n), name=n) for n in ("Vuk", "Abhi", "Jody")]
    ed_id = {e["name"]: e["id"] for e in editors}
    for e in edits:
        e["editor_id"] = ed_id.get(e["editor"])

    # ------------------------------------------------ write CSVs
    def write_csv(name, rows, cols):
        with open(os.path.join(OUT, name), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(cols)
            for r in rows:
                w.writerow(["|".join(r[c]) if isinstance(r[c], list) else r[c] for c in cols])

    ccols = ["id", "first_name", "last_name", "email", "other_emails", "phone", "contact_type", "family_name",
             "parent_child", "lead_status", "temperature", "priority", "lead_source", "knows_me", "referred_by",
             "tags", "notes", "kit_subscriber_id", "kit_state", "kit_tags", "airtable_ids", "needs_review"]
    write_csv("contacts.csv", contacts, ccols)
    dcols = ["id", "contact_id", "stage", "situation", "sales_stage_old", "price_quoted", "discovery_call", "sales_call"]
    write_csv("deals.csv", deals, dcols)
    tcols = ["id", "contact_id", "deal_id", "occurred_on", "channel", "direction", "summary", "source_ref", "created_by"]
    write_csv("touches.csv", touches, tcols)
    acols = ["id", "contact_id", "deal_id", "due_on", "channel", "title", "draft", "status"]
    write_csv("actions.csv", actions, acols)
    write_csv("projects.csv", projects, ["id", "family_name", "started_on"])
    ecols = ["id", "airtable_id", "project_id", "editor_id", "who", "session_type", "session_number", "status",
             "session_at", "budget_pence", "budget_text", "payment_status", "onboarding", "notes"]
    write_csv("edits.csv", edits, ecols)

    # ------------------------------------------------ SQL
    sql = ["-- Generated by clean_airtable.py on 2026-11-14. Contains personal data: never commit.\n",
           "-- Run after 01_schema.sql. Safe to re-run.\nbegin;\n\n"]
    sql.append(insert("editors", editors, ["id", "name"], "(name) do nothing"))
    cc = [c for c in contacts]
    sql.append(insert("contacts", cc, [c for c in ccols if c not in ("other_emails", "kit_tags", "tags", "airtable_ids")] + ["created_at"],
                      "(id) do nothing").replace("insert into contacts", "insert into contacts", 1))
    # arrays need their own casts
    for c in cc:
        sets = []
        if c["other_emails"]:
            sets.append(f"other_emails = {q(c['other_emails'])}::citext[]")
        for k in ("tags", "kit_tags", "airtable_ids"):
            if c[k]:
                sets.append(f"{k} = {q(c[k])}")
        if sets:
            sql.append(f"update contacts set {', '.join(sets)} where id = {q(c['id'])};\n")
    sql.append("\n")
    sql.append(insert("deals", deals, dcols).replace("values", "values", 1))
    sql.append(insert("touches", touches, tcols))
    sql.append(insert("actions", actions, acols))
    sql.append(insert("projects", projects, ["id", "family_name", "started_on"], "(family_name) do nothing"))
    sql.append(insert("edits", edits, ecols, "(airtable_id) do nothing"))
    sql.append("commit;\n")
    text = "".join(sql)
    # enum columns need casts from text literals: Postgres does this implicitly for unknown literals, so no casts needed
    open(os.path.join(OUT, "02_import.sql"), "w").write(text)

    # ------------------------------------------------ review file
    n_raw = len(crm)
    merged = sum(len(c["airtable_ids"]) - 1 for c in contacts if len(c["airtable_ids"]) > 1)
    lines = ["# Import review, 14 Nov 2026", "",
             f"- Airtable Full CRM rows: {n_raw}. Contacts after merging shared emails: {sum(1 for c in contacts if c['airtable_ids'])} ({merged} rows merged in).",
             f"- Kit subscribers added who are not in Airtable: {len(kit_unmatched)}.",
             f"- Contacts by type: {dict(collections.Counter(c['contact_type'] for c in contacts))}.",
             f"- Deals: {len(deals)}, by stage {dict(collections.Counter(d['stage'] for d in deals))}.",
             f"- Touches (last logged action per contact): {len(touches)}.",
             f"- Open actions: {len(actions)}, of which {len(stale)} are live leads with no date or a date over 30 days old (titled \"review: stale\").",
             f"- Projects: {len(projects)}. Edits: {len(edits)}.", "",
             f"- Next action dates that clashed across the three Airtable date fields: {sum(1 for c in contacts if any(f.startswith('next action dates clashed') for f in c['flags']))} contacts. The latest date was kept; each row's needs_review field lists the dates.",
             f"- Kit subscribers matched to an Airtable contact: {sum(1 for c in contacts if c['kit_subscriber_id'] and c['airtable_ids'])}.",
             "", "Airtable's editor \"Jodie\" is imported as \"Jody\".", "",
             "## Rows to check by eye", ""]
    for c in sorted(contacts, key=lambda c: (c["last_name"] or "", c["first_name"] or "")):
        shown = [f for f in c["flags"] if not f.startswith(("next action dates clashed", "no email", "in Kit, not in Airtable"))]
        if shown:
            lines.append(f"- **{c['first_name'] or ''} {c['last_name'] or ''}** ({c['email'] or 'no email'}): {'; '.join(shown)}")
    lines += ["", "## Editor Pipeline", ""] + [f"- {f}" for f in edit_flags] + [""]
    lines += ["## Live leads with stale or missing dates", ""] + \
             [f"- {c['first_name']} {c['last_name']}: stage {c['stage']}, date {c['next_date'] or 'none'}" for c in stale]
    open(os.path.join(OUT, "review.md"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[:10]))


if __name__ == "__main__":
    main()
