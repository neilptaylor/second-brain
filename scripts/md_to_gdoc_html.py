#!/usr/bin/env python3
"""Markdown to Google-Docs-safe HTML, keeping Neil's line spacing.

Why this exists (lesson, 7 Dec 2026): Drive's HTML import gives every <p>
zero space before and after. So when each line became its own <p>, the
blank lines between beats vanished and the whole email read as one stacked
block. Neil had to put every gap back by hand.

The rule this script enforces:
  - a line break inside a block      -> next line, no gap (stacked lines)
  - a blank line between two blocks  -> an empty paragraph <p><br></p> (a visible gap)
  - two blank lines                  -> two empty paragraphs
Headings, lists, tables and rules carry their own spacing, so no empty
paragraph is added next to them.

Usage: python3 scripts/md_to_gdoc_html.py in.md [out.html]
Upload the HTML with the Drive connector's create_file, contentMimeType
text/html, so it converts to a Google Doc. Then open it and check one email.
"""
import html
import re
import sys

GAP = "<p><br></p>"


def inline(text: str) -> str:
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    return t


def convert(md: str) -> str:
    lines = md.replace("\r\n", "\n").split("\n")
    out = []
    i = 0
    pending_gaps = 0      # blank lines seen since the last block
    last_kind = None      # 'p', 'h', 'list', 'table', 'hr', 'quote'

    def emit(kind, chunk):
        nonlocal pending_gaps, last_kind
        if (pending_gaps and last_kind not in (None, "h", "hr")
                and kind not in ("h", "hr")):
            out.extend([GAP] * pending_gaps)
        pending_gaps = 0
        out.append(chunk)
        last_kind = kind

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            pending_gaps += 1
            i += 1
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", s)
        if m:
            n = len(m.group(1))
            emit("h", f"<h{n}>{inline(m.group(2))}</h{n}>")
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
            emit("hr", "<hr>")
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.match(r"^:?-{2,}:?$", c) for c in cells):
                    rows.append(cells)
                i += 1
            body = []
            for r, cells in enumerate(rows):
                tag = "th" if r == 0 else "td"
                body.append("<tr>" + "".join(
                    f"<{tag}>{'<b>' if r == 0 else ''}{inline(c)}{'</b>' if r == 0 else ''}</{tag}>"
                    for c in cells) + "</tr>")
            emit("table", '<table border="1" cellpadding="4">' + "".join(body) + "</table>")
            continue
        if re.match(r"^([-*]|\d+\.)\s+", s):
            ordered = bool(re.match(r"^\d+\.", s))
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i]))
                i += 1
            tag = "ol" if ordered else "ul"
            emit("list", f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if s.startswith(">"):
            block = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                block.append(lines[i].strip()[1:].strip())
                i += 1
            paras, cur = [], []
            for b in block:
                if b:
                    cur.append(inline(b))
                else:
                    if cur:
                        paras.append(cur)
                    cur = []
            if cur:
                paras.append(cur)
            chunk = GAP.join(
                "".join(f'<p style="margin-left:36pt"><i>{x}</i></p>' for x in p) for p in paras)
            emit("quote", chunk)
            continue
        # plain block: consecutive non-blank lines, each its own stacked paragraph
        block = []
        while i < len(lines) and lines[i].strip() and not re.match(
                r"^(#{1,3}\s|\||>|([-*]|\d+\.)\s|(-{3,}|\*{3,}|_{3,})$)", lines[i].strip()):
            block.append(lines[i].strip())
            i += 1
        emit("p", "".join(f"<p>{inline(x)}</p>" for x in block))
    return "<html><body>\n" + "\n".join(out) + "\n</body></html>\n"


if __name__ == "__main__":
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else re.sub(r"\.md$", ".html", src)
    with open(src, encoding="utf-8") as f:
        result = convert(f.read())
    with open(dst, "w", encoding="utf-8") as f:
        f.write(result)
    print(dst)
