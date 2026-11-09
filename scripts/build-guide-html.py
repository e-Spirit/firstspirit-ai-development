#!/usr/bin/env python3
"""Builds the HTML twin of a Markdown guide: the same text, each "## " section in a drop-down, every prompt and command with a
Copy button, styled with the example's design system. The Markdown stays the source; the HTML is generated and committed next
to it, so it opens from GitHub, a download or the file system without a build.

  scripts/build-guide-html.py examples/rheinrausch/GUIDE-A.md examples/rheinrausch/WHEN-STUCK.md    # writes GUIDE-A.html ...
  scripts/build-guide-html.py --check FILE.md ...                                                    # exit 1 when a twin is stale

The Markdown subset it reads (what the guides use, nothing more): "# " title, "## " sections, "---" rules, paragraphs, "> "
block quotes (rendered as a prompt to copy), fenced code (rendered as a command to copy), "- " and "1. " lists with indented
continuation lines (a fence or a quote inside an item is fine), pipe tables, inline `code`, **bold** and [text](url). A paragraph
"**Time.** ..." right after a step heading becomes the step's time badge; "*While it runs:* ..." is a reading task for the wait.
The design system is linked by a path relative to the page (--assets, default design-system), not copied.
"""
import argparse
import html
import re
import sys
from pathlib import Path

ASSETS = "design-system"

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{assets}/css/tokens.css">
<link rel="stylesheet" href="{assets}/css/components.css">
<link rel="stylesheet" href="{assets}/css/extras.css">
<style>
  .g-wrap{{max-width:60rem;margin:0 auto;padding:var(--rr-space-6) var(--rr-space-5) var(--rr-space-9)}}
  .g-hero h1{{font-size:clamp(2rem,6vw,3rem);margin:0 0 var(--rr-space-4)}}
  .g-intro{{max-width:46rem}}
  .g-intro p{{margin:0 0 var(--rr-space-3)}}
  .g-nav{{font-size:var(--rr-text-sm);margin:var(--rr-space-4) 0 var(--rr-space-6)}}
  .g-nav a{{color:var(--rr-blau);font-weight:700}}
  .g-step{{background:#fff;border:3px solid var(--rr-blau);border-radius:var(--rr-radius-lg);box-shadow:var(--rr-shadow-pop);margin-bottom:var(--rr-space-5);overflow:hidden}}
  .g-step.is-done{{box-shadow:none}}
  .g-head{{display:flex;align-items:center;gap:var(--rr-space-4);padding:var(--rr-space-4) var(--rr-space-5);cursor:pointer;list-style:none}}
  .g-head::-webkit-details-marker{{display:none}}
  .g-num{{flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--rr-blau);color:var(--rr-gelb);font:800 1.1rem/1 var(--rr-font-heading)}}
  .g-step.is-done .g-num{{background:var(--rr-gruen);color:var(--rr-ink)}}
  .g-title{{font:800 var(--rr-text-lg)/1.15 var(--rr-font-heading);color:var(--rr-blau);margin:0}}
  .g-chev{{margin-left:auto;color:var(--rr-blau);font-weight:700;transition:transform .15s ease}}
  details[open] > .g-head .g-chev{{transform:rotate(90deg)}}
  .g-body{{padding:0 var(--rr-space-5) var(--rr-space-5)}}
  .g-body > p, .g-body > ul, .g-body > ol{{max-width:46rem}}
  .g-body p{{margin:0 0 var(--rr-space-3)}}
  .g-body ul,.g-body ol{{margin:0 0 var(--rr-space-3);padding-left:1.3em}} .g-body li{{margin-bottom:.4em}}
  .g-body li > p{{margin:0 0 .4em}}
  .g-goal{{font-size:var(--rr-text-lg)}}
  .g-see{{background:var(--rr-tint-gruen);border-radius:var(--rr-radius-md);padding:var(--rr-space-4);margin:0 0 var(--rr-space-4);max-width:46rem}}
  .g-see p:last-child{{margin:0}}
  .g-stop{{background:var(--rr-tint-gelb);border:3px solid var(--rr-blau);border-radius:var(--rr-radius-md);padding:var(--rr-space-4);margin:0 0 var(--rr-space-4);max-width:46rem}}
  .g-stop p:last-child{{margin:0}}
  .g-time{{margin-left:var(--rr-space-3);font-size:var(--rr-text-xs);font-weight:800;letter-spacing:.05em;color:var(--rr-blau);background:var(--rr-tint-cyan);border-radius:999px;padding:.25em .8em;white-space:nowrap}}
  .g-time-note{{font-size:var(--rr-text-sm);color:rgba(11,45,107,.8)}}
  .g-wait{{border-left:4px solid var(--rr-gelb);padding-left:var(--rr-space-3);font-size:var(--rr-text-sm)}}
  .g-table{{border-collapse:collapse;margin:0 0 var(--rr-space-4);font-size:var(--rr-text-sm);max-width:52rem}}
  .g-table th,.g-table td{{border:2px solid rgba(11,45,107,.2);padding:.5em .8em;text-align:left;vertical-align:top}}
  .g-table th{{background:var(--rr-tint-cyan);color:var(--rr-blau)}}
  .g-opt{{margin-left:var(--rr-space-3);font-size:var(--rr-text-xs);font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--rr-pink-ink);border:2px solid var(--rr-pink-ink);border-radius:999px;padding:.2em .7em;white-space:nowrap}}
  .g-body > ol.g-tasks{{list-style:none;padding-left:0;max-width:52rem;counter-reset:task}}
  .g-tasks > li{{counter-increment:task;position:relative;border-left:8px solid var(--rr-blau);background:var(--rr-tint-cyan);border-radius:var(--rr-radius-md);padding:var(--rr-space-3) var(--rr-space-4) var(--rr-space-3) var(--rr-space-5);margin:0 0 var(--rr-space-3)}}
  .g-tasks > li::before{{content:counter(task);position:absolute;left:-1.2rem;top:.6rem;width:1.7rem;height:1.7rem;border-radius:50%;background:var(--rr-blau);color:#fff;font:800 .85rem/1.7rem var(--rr-font-heading);text-align:center}}
  .g-tasks > li.g-lane-design,.g-tasks > li.g-lane-project{{border-left-color:var(--rr-pink-ink);background:var(--rr-tint-pink)}}
  .g-tasks > li.g-lane-design::before,.g-tasks > li.g-lane-project::before{{background:var(--rr-pink-ink)}}
  .g-tasks > li.g-lane-hand{{border-left-color:var(--rr-gelb);background:var(--rr-tint-gelb)}}
  .g-tasks > li.g-lane-hand::before{{background:var(--rr-gelb);color:var(--rr-ink)}}
  .g-lane{{display:inline-block;font-size:var(--rr-text-xs);font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--rr-blau);margin-right:.5em}}
  .g-lane-design .g-lane,.g-lane-project .g-lane{{color:var(--rr-pink-ink)}}
  .g-see-line{{border-left:4px solid var(--rr-gruen);padding-left:var(--rr-space-3);font-size:var(--rr-text-sm)}}
  .g-check{{background:var(--rr-tint-gruen);border:3px solid var(--rr-gruen);border-radius:var(--rr-radius-md);padding:var(--rr-space-4);margin:var(--rr-space-4) 0;max-width:46rem;font-weight:700}}
  .g-check p:last-child{{margin:0}}
  .g-stuck > li{{list-style:none;border:2px solid rgba(11,45,107,.25);border-radius:var(--rr-radius-sm);padding:var(--rr-space-3) var(--rr-space-4);margin:0 0 var(--rr-space-2)}}
  .g-stuck{{padding-left:0 !important;max-width:52rem !important}}
  .g-code{{margin:0 0 var(--rr-space-4);max-width:52rem}}
  .g-box{{position:relative}}
  .g-code .g-label{{font-weight:700;color:var(--rr-blau);margin-bottom:var(--rr-space-2);font-size:var(--rr-text-sm);text-transform:uppercase;letter-spacing:.1em}}
  .g-code pre{{margin:0;background:var(--rr-ink);color:#E8ECF8;border-radius:var(--rr-radius-sm);padding:var(--rr-space-4);padding-right:90px;overflow:auto;font:500 .875rem/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;white-space:pre-wrap;word-break:break-word}}
  .g-code.g-prompt pre{{background:var(--rr-blau)}}
  .g-copy{{position:absolute;top:var(--rr-space-2);right:var(--rr-space-2)}}
  .g-copy.rr-btn{{padding:.45em .9em;font-size:var(--rr-text-xs);box-shadow:2px 2px 0 var(--rr-blau);border-width:2px}}
  code{{font:500 .9em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--rr-tint-cyan);padding:.1em .35em;border-radius:4px}}
  pre code{{background:none;padding:0;font:inherit}}
  .g-done{{display:flex;align-items:center;gap:var(--rr-space-3);margin-top:var(--rr-space-4);font-weight:700}}
  .g-done input{{width:22px;height:22px;accent-color:var(--rr-gruen)}}
  .g-plain{{max-width:46rem;margin:0 0 var(--rr-space-6)}}
  .g-plain h2{{font-size:var(--rr-text-lg);color:var(--rr-blau);margin:0 0 var(--rr-space-3)}}
  .g-foot{{margin-top:var(--rr-space-7);font-size:var(--rr-text-sm);max-width:46rem}}
</style>
</head>
<body>
<header class="rr-header"><div class="rr-container rr-header__inner">
<img class="rr-header__logo" src="{assets}/logos/rheinrausch-horizontal-light.svg" alt="RheinRausch">
<span class="rr-badge rr-badge--flat" style="margin-left:auto">{badge}</span>
</div></header>
<main class="g-wrap">
<section class="g-hero">
<h1>{title}</h1>
<div class="g-intro">
{intro}
</div>
<p class="g-nav">{nav}</p>
</section>
{sections}
<p class="g-foot">Generated from <code>{source}</code> by <code>scripts/build-guide-html.py</code>; the Markdown is the source, edit it there and rebuild.
Open all steps: <a href="?open=all">?open=all</a>.</p>
</main>
<script>
(function () {{
  var KEY = {key};
  var done = {{}};
  try {{ done = JSON.parse(localStorage.getItem(KEY) || '{{}}') || {{}}; }} catch (e) {{}}
  function copyText(text, btn) {{
    function ok() {{ var o = btn.textContent; btn.textContent = 'Copied'; setTimeout(function () {{ btn.textContent = o; }}, 1400); }}
    function fallback() {{ var t = document.createElement('textarea'); t.value = text; t.style.position = 'fixed'; t.style.opacity = '0'; document.body.appendChild(t); t.select(); try {{ document.execCommand('copy'); ok(); }} catch (e) {{}} document.body.removeChild(t); }}
    if (navigator.clipboard && navigator.clipboard.writeText) {{ navigator.clipboard.writeText(text).then(ok, fallback); }} else {{ fallback(); }}
  }}
  [].forEach.call(document.querySelectorAll('.g-box'), function (box) {{
    var pre = box.querySelector('pre'), b = document.createElement('button');
    b.type = 'button'; b.className = 'rr-btn g-copy'; b.textContent = 'Copy';
    b.addEventListener('click', function () {{ copyText(pre.textContent, b); }});
    box.appendChild(b);
  }});
  var openAll = /[?&]open=all/.test(location.search);
  [].forEach.call(document.querySelectorAll('details.g-step'), function (d, i) {{
    var id = d.id, cb = d.querySelector('.g-done input');
    if (done[id]) d.classList.add('is-done');
    if (openAll || (i === 0 && !done[id])) d.open = true;
    if (location.hash === '#' + id) d.open = true;
    if (cb) {{ cb.checked = !!done[id]; cb.addEventListener('change', function () {{ done[id] = cb.checked; d.classList.toggle('is-done', cb.checked); try {{ localStorage.setItem(KEY, JSON.stringify(done)); }} catch (e) {{}} }}); }}
  }});
  window.addEventListener('hashchange', function () {{ var d = document.getElementById(location.hash.slice(1)); if (d && d.tagName === 'DETAILS') d.open = true; }});
}})();
</script>
</body>
</html>
"""


# ---------------------------------------------------------------- inline

def inline(text):
    """Escape, then `code`, **bold** and [text](url). Code spans are kept out of the other two, bold may span them."""
    spans = []

    def keep(m):
        spans.append("<code>%s</code>" % html.escape(m.group(1)))
        return "\x00%d\x00" % (len(spans) - 1)

    s = re.sub(r"`([^`]+)`", keep, text)
    s = _bold_links(html.escape(s))
    return re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m.group(1))], s)


def _bold_links(s):
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<em>\1</em>", s)
    return s


# ---------------------------------------------------------------- blocks

def parse(lines):
    """A list of blocks: ('h1'|'h2', text) ('p', text) ('quote', text) ('code', lang, text) ('ul'|'ol', [items]) ('table', rows)
    ('hr',).
    An item is itself a list of blocks."""
    blocks, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("# "):
            blocks.append(("h1", line[2:].strip())); i += 1
        elif line.startswith("## "):
            blocks.append(("h2", line[3:].strip())); i += 1
        elif line.strip() == "---":
            blocks.append(("hr",)); i += 1
        elif line.startswith("```"):
            lang, body = line[3:].strip(), []
            i += 1
            while i < n and not lines[i].startswith("```"):
                body.append(lines[i]); i += 1
            i += 1
            blocks.append(("code", lang, "\n".join(body)))
        elif line.startswith("|"):
            rows = []
            while i < n and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            blocks.append(("table", rows))
        elif line.startswith(">"):
            body = []
            while i < n and lines[i].startswith(">"):
                body.append(lines[i][1:].lstrip(" ")); i += 1
            # hard wraps inside a quoted paragraph are the Markdown's, not the prompt's: join them; a bare ">" keeps a
            # paragraph break, a line ending in two spaces (Markdown's hard break) keeps its line break
            paras, cur = [], []
            for ln in body:
                if ln.strip():
                    cur.append(ln.strip() + ("\n" if ln.endswith("  ") else " "))
                elif cur:
                    paras.append("".join(cur).strip()); cur = []
            if cur:
                paras.append("".join(cur).strip())
            blocks.append(("quote", "\n\n".join(paras)))
        elif re.match(r"(-|\d+\.) ", line):
            kind = "ul" if line.startswith("- ") else "ol"
            items = []
            while i < n and re.match(r"(-|\d+\.) ", lines[i]) and (lines[i].startswith("- ")) == (kind == "ul"):
                head = re.match(r"(-|\d+\.) ", lines[i]).end()
                item = [lines[i][head:]]
                i += 1
                while i < n and (lines[i].startswith(" ") or not lines[i].strip()):
                    if not lines[i].strip() and (i + 1 >= n or not lines[i + 1].startswith(" ")):
                        break
                    item.append(lines[i][head:] if lines[i].startswith(" " * head) else lines[i].lstrip(" "))
                    i += 1
                items.append(parse(item))
                # a blank line between two items of the same list does not end it
                j = i
                while j < n and not lines[j].strip():
                    j += 1
                if j < n and re.match(r"(-|\d+\.) ", lines[j]) and lines[j].startswith("- ") == (kind == "ul"):
                    i = j
            blocks.append((kind, items))
        else:
            body = []
            while i < n and lines[i].strip() and not re.match(r"(#|>|```|- |\d+\. |\||---$)", lines[i]):
                body.append(lines[i].strip()); i += 1
            blocks.append(("p", " ".join(body)))
    return blocks


# ---------------------------------------------------------------- render

def code_block(label, text, prompt=False):
    cls = "g-code g-prompt" if prompt else "g-code"
    return '<div class="%s"><div class="g-label">%s</div><div class="g-box"><pre>%s</pre></div></div>' % (
        cls, html.escape(label), html.escape(text))


LEAD_SEE = ("**You should see", "**If the test failed", "**Empty project", "**Only now the solution", "**Optional:")
LEAD_STOP = ("**Good enough to stop here",)
LEAD_CHECK = ("**Done when",)
LEAD_TIME = "**Time.**"
LANES = {"Build": "build", "Design": "design", "By hand": "hand", "Headless": "build", "Project": "project"}
LANE_RE = re.compile(r"^\*\*(%s)\.\*\*\s*" % "|".join(re.escape(k) for k in LANES))


def render_blocks(blocks, counters):
    out = []
    for b in blocks:
        kind = b[0]
        if kind == "p":
            text = b[1]
            cls = ""
            if text.startswith("**Goal.**"):
                cls = ' class="g-goal"'
            elif text.startswith(LEAD_STOP):
                out.append('<div class="g-stop"><p>%s</p></div>' % inline(text)); continue
            elif text.startswith(LEAD_CHECK):
                out.append('<div class="g-check"><p>%s</p></div>' % inline(text)); continue
            elif text.startswith(LEAD_SEE):
                out.append('<div class="g-see"><p>%s</p></div>' % inline(text)); continue
            elif text.startswith("*See:*"):
                cls = ' class="g-see-line"'
            elif text.startswith("*While it runs:*"):
                cls = ' class="g-wait"'
            elif text.startswith(LEAD_TIME):
                cls = ' class="g-time-note"'
                text = text[len(LEAD_TIME):].strip()
            m = LANE_RE.match(text)
            if m:
                lane = LANES[m.group(1)]
                counters["lane"] = lane
                text = text[m.end():]
                out.append('<p%s><span class="g-lane">%s</span>%s</p>' % (cls, html.escape(m.group(1)), inline(text))); continue
            out.append("<p%s>%s</p>" % (cls, inline(text)))
        elif kind == "quote":
            out.append(code_block("Prompt: paste as it is", b[1], prompt=True))
        elif kind == "code":
            out.append(code_block(b[1] or "command", b[2]))
        elif kind in ("ul", "ol"):
            stuck = kind == "ul" and out and out[-1].startswith("<p><strong>If stuck.</strong>")
            items, lanes = [], 0
            for item in b[1]:
                counters["lane"] = ""
                inner = render_blocks(item, counters)
                lane = counters["lane"]
                lanes += bool(lane)
                items.append('<li%s>%s</li>' % (' class="g-lane-%s"' % lane if lane else "", inner))
            cls = ' class="g-stuck"' if stuck else (' class="g-tasks"' if kind == "ol" and lanes else "")
            out.append("<%s%s>%s</%s>" % (kind, cls, "".join(items), kind))
        elif kind == "table":
            rows = b[1]
            if rows:
                head = "".join("<th>%s</th>" % inline(c) for c in rows[0])
                body = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in rows[1:])
                out.append('<table class="g-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (head, body))
        elif kind == "hr":
            pass
        elif kind == "h2":
            out.append("<h2>%s</h2>" % inline(b[1]))
    return "".join(out)


def build(md_text, source_name, assets=ASSETS):
    blocks = parse(md_text.splitlines())
    title = next((b[1] for b in blocks if b[0] == "h1"), source_name)
    sections, cur = [], None
    intro = []
    for b in blocks:
        if b[0] == "h1":
            continue
        if b[0] == "h2":
            cur = {"title": b[1], "blocks": []}
            sections.append(cur)
        elif cur is None:
            intro.append(b)
        else:
            cur["blocks"].append(b)
    counters = {"lane": ""}
    parts, nav, steps = [], [], 0
    for s in sections:
        m = re.match(r"(\d+)\.\s+(.*)", s["title"])
        time = ""
        if m and s["blocks"] and s["blocks"][0][0] == "p" and s["blocks"][0][1].startswith(LEAD_TIME):
            # the first sentence is the badge, the rest (the source of the number) stays in the body
            text = s["blocks"][0][1][len(LEAD_TIME):].strip()
            first, _, rest = text.partition(". ")
            time = '<span class="g-time">%s</span>' % inline(first.rstrip("."))
            s["blocks"] = ([("p", LEAD_TIME + " " + rest)] if rest.strip() else []) + s["blocks"][1:]
        body = render_blocks(s["blocks"], counters)
        if m:
            steps += 1
            sid = "step-%s" % m.group(1)
            stitle, opt = m.group(2), ""
            if stitle.lower().endswith("(optional)"):
                stitle, opt = stitle[:-len("(optional)")].strip(), '<span class="g-opt">optional</span>'
            nav.append('<a href="#%s">%s</a>' % (sid, html.escape(m.group(1))))
            parts.append(
                '<details class="g-step" id="%s"><summary class="g-head"><span class="g-num">%s</span>'
                '<h2 class="g-title">%s</h2>%s%s<span class="g-chev">&#9654;</span></summary><div class="g-body">%s'
                '<label class="g-done"><input type="checkbox"><span>I am done with this (only you see this)</span></label>'
                '</div></details>' % (sid, html.escape(m.group(1)), inline(stitle), time, opt, body))
        else:
            parts.append('<section class="g-plain"><h2>%s</h2>%s</section>' % (inline(s["title"]), body))
    key = "rr-guide-" + re.sub(r"[^a-z0-9]+", "-", source_name.lower())
    return PAGE.format(
        title=html.escape(title), assets=assets, badge="%d steps" % steps if steps else "",
        intro=render_blocks(intro, counters), nav="Jump to: " + " · ".join(nav) if nav else "",
        sections="\n".join(parts), source=html.escape(source_name), key='"%s"' % key)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+", help="Markdown guides; the twin is written next to each as <name>.html")
    ap.add_argument("--check", action="store_true", help="only compare; exit 1 when a twin is missing or stale")
    ap.add_argument("--assets", default=ASSETS, help="the design system, as a path relative to the page")
    a = ap.parse_args(argv)
    stale = 0
    for f in a.files:
        src = Path(f)
        out = src.with_suffix(".html")
        page = build(src.read_text(encoding="utf-8"), src.name, a.assets)
        if a.check:
            if not out.exists() or out.read_text(encoding="utf-8") != page:
                print("stale: %s (run scripts/build-guide-html.py %s)" % (out, src)); stale += 1
            else:
                print("current: %s" % out)
        else:
            out.write_text(page, encoding="utf-8")
            print("wrote %s" % out)
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
