"""Build one web page per topic from the published Markdown notes and gallery cards.

Writes topics/*.html, topic sitemap entries and the gallery licence block. Edit the notes, or the
titles and descriptions below, then run this script. Do not edit topics/*.html by hand.
Uses only the Python standard library.
"""
import argparse
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "topics"
SITE = "https://nelsambrose.github.io/ISO-42001-Visual-Library/"
REPO = "https://github.com/nelsambrose/ISO-42001-Visual-Library"
# Keep the original batch dates fixed. Record later changes by slug only.
PUBLISHED = {"iso-42001-and-the-eu-ai-act": "2026-12-31"}
MODIFIED = {}  # Use "index" for the topic directory.


def page_dates(slug):
    published = PUBLISHED.get(slug, "2026-12-28")
    modified = MODIFIED.get(slug, max("2026-12-31", published))
    if date.fromisoformat(modified) < date.fromisoformat(published):
        raise ValueError(f"{slug} modified before publication")
    return published, modified


START, END = "<!-- Topic pages: start -->", "<!-- Topic pages: end -->"

R, C, D = "cards/reference/", "cards/annex-a/reference/control/", "cards/annex-a/reference/domain/"
A, P = "cards/audit/reference/", "cards/ai-principles/reference/iso-42001-ai-principles-principle-"

# (section name, [(slug, note, heading, short name, description)])
SECTIONS = [
    ("Start here", [
        ("iso-42001-overview", R + "overview.md", "ISO 42001 Explained: An Overview", "ISO 42001 overview",
         "What ISO/IEC 42001 is, who it is for, how Clauses 4 to 10 and Annex A fit together, and what an AI management system does. With free infographics."),
        ("annex-a-controls", None, "ISO 42001 Annex A Controls: The Full List", "All 38 Annex A controls",
         "All 38 ISO 42001 Annex A controls in nine groups, A.2 to A.10, with a plain-English guide and a free infographic for each group."),
        ("iso-42001-and-the-eu-ai-act", R + "iso-42001-and-the-eu-ai-act.md", "ISO 42001 and the EU AI Act", "ISO 42001 and the EU AI Act",
         "How ISO/IEC 42001 relates to the EU AI Act: a visual guide to AI governance, risk management, human oversight and documentation requirements."),
    ]),
    ("Clauses 4 to 10", [
        ("clause-04-context-of-the-organisation", R + "clause-04-context-of-the-organisation.md", "ISO 42001 Clause 4: Context of the Organisation", "Clause 4: Context of the Organisation",
         "ISO 42001 Clause 4 in plain English: internal and external issues, interested parties and the scope of your AI management system. With audit questions."),
        ("clause-05-leadership", R + "clause-05-leadership.md", "ISO 42001 Clause 5: Leadership", "Clause 5: Leadership",
         "ISO 42001 Clause 5 in plain English: leadership commitment, the AI policy, and roles and responsibilities. With audit questions and free infographics."),
        ("clause-06-planning", R + "clause-06-planning.md", "ISO 42001 Clause 6: Planning and AI Risk Guide", "Clause 6: Planning",
         "ISO 42001 Clause 6 explained in plain English: AI risk assessment, risk treatment, the Statement of Applicability and AI objectives, with examples for auditors."),
        ("clause-07-support", R + "clause-07-support.md", "ISO 42001 Clause 7: Support", "Clause 7: Support",
         "ISO 42001 Clause 7 in plain English: resources, competence, awareness, communication and documented information. With audit questions."),
        ("clause-08-operation", R + "clause-08-operation.md", "ISO 42001 Clause 8: Operation", "Clause 8: Operation",
         "ISO 42001 Clause 8 in plain English: operational control, and carrying out AI risk assessment, risk treatment and impact assessment in practice."),
        ("clause-09-performance-evaluation", R + "clause-09-performance-evaluation.md", "ISO 42001 Clause 9: Performance Evaluation", "Clause 9: Performance Evaluation",
         "ISO 42001 Clause 9 in plain English: monitoring and measurement, internal audit and management review. With audit questions and free infographics."),
        ("clause-10-improvement", R + "clause-10-improvement.md", "ISO 42001 Clause 10: Improvement", "Clause 10: Improvement",
         "ISO 42001 Clause 10 in plain English: continual improvement, nonconformity and corrective action. With audit questions and free infographics."),
    ]),
    ("Annex A control groups", [
        ("annex-a-02-policies-related-to-ai", C + "a-02-policies-related-to-ai.md", "ISO 42001 Annex A.2: Policies Related to AI", "A.2: Policies Related to AI",
         "ISO 42001 Annex A.2 explained: the AI policy controls A.2.2 to A.2.4, with practical guidance, example evidence and common audit questions."),
        ("annex-a-03-internal-organisation", C + "a-03-internal-organisation.md", "ISO 42001 Annex A.3: Internal Organisation", "A.3: Internal Organisation",
         "ISO 42001 Annex A.3 explained: AI roles and responsibilities and reporting of concerns, with practical guidance, evidence and audit questions."),
        ("annex-a-04-resources-for-ai-systems", C + "a-04-resources-for-ai-systems.md", "ISO 42001 Annex A.4: Resources for AI Systems", "A.4: Resources for AI Systems",
         "ISO 42001 Annex A.4 explained: documenting data, tooling, computing and human resources for AI systems, with evidence and audit questions."),
        ("annex-a-05-assessing-impacts-of-ai-systems", C + "a-05-assessing-impacts-of-ai-systems.md", "ISO 42001 Annex A.5: Assessing Impacts of AI Systems", "A.5: Assessing Impacts of AI Systems",
         "ISO 42001 Annex A.5 explained: AI system impact assessment for individuals, groups and society, with practical guidance and audit questions."),
        ("annex-a-06-ai-system-life-cycle", C + "a-06-ai-system-life-cycle.md", "ISO 42001 Annex A.6: AI System Life Cycle", "A.6: AI System Life Cycle",
         "ISO 42001 Annex A.6 explained: life cycle controls from requirements and design to deployment, operation, monitoring and event logs."),
        ("annex-a-07-data-for-ai-systems", C + "a-07-data-for-ai-systems.md", "ISO 42001 Annex A.7: Data for AI Systems", "A.7: Data for AI Systems",
         "ISO 42001 Annex A.7 explained: data acquisition, quality, provenance and preparation for AI systems, with example evidence and audit questions."),
        ("annex-a-08-information-for-interested-parties", C + "a-08-information-for-interested-parties.md", "ISO 42001 Annex A.8: Information for Interested Parties", "A.8: Information for Interested Parties",
         "ISO 42001 Annex A.8 explained: user information, external reporting and communicating incidents, with practical guidance and audit questions."),
        ("annex-a-09-use-of-ai-systems", C + "a-09-use-of-ai-systems.md", "ISO 42001 Annex A.9: Use of AI Systems", "A.9: Use of AI Systems",
         "ISO 42001 Annex A.9 explained: processes, objectives and intended use for responsible use of AI systems, with evidence and audit questions."),
        ("annex-a-10-third-party-and-customer-relationships", C + "a-10-third-party-and-customer-relationships.md", "ISO 42001 Annex A.10: Third-Party and Customer Relationships", "A.10: Third-Party and Customer Relationships",
         "ISO 42001 Annex A.10 explained: allocating responsibilities, suppliers and customers in AI relationships, with evidence and audit questions."),
    ]),
    ("Annex A teaching domains", [
        ("annex-a-governance-domain", D + "governance.md", "ISO 42001 Annex A: Governance Domain", "Governance domain",
         "The Governance teaching domain groups ISO 42001 Annex A controls on AI policy and internal organisation, A.2 and A.3, in one simple view."),
        ("annex-a-organisation-domain", D + "organisation.md", "ISO 42001 Annex A: Organisation Domain", "Organisation domain",
         "The Organisation teaching domain groups ISO 42001 Annex A controls on resources and impact assessment, A.4 and A.5, in one simple view."),
        ("annex-a-operation-domain", D + "operation.md", "ISO 42001 Annex A: Operation Domain", "Operation domain",
         "The Operation teaching domain groups ISO 42001 Annex A controls on the AI system life cycle and data, A.6 and A.7, in one simple view."),
        ("annex-a-relationships-domain", D + "relationships.md", "ISO 42001 Annex A: Relationships Domain", "Relationships domain",
         "The Relationships teaching domain groups ISO 42001 Annex A controls on information, use of AI and third parties, A.8 to A.10."),
    ]),
    ("Audit readiness", [
        ("audit-01-what-an-auditor-looks-for", A + "audit-01-what-an-auditor-actually-looks-for.md", "ISO 42001 Audit: What an Auditor Actually Looks For", "What an auditor actually looks for",
         "How an ISO 42001 auditor thinks: the five things they check in every area, what counts as evidence, and how to prepare without a last-minute rush."),
        ("audit-02-evidence-vs-good-intentions", A + "audit-02-evidence-vs-good-intentions.md", "ISO 42001 Audit: Evidence vs Good Intentions", "Evidence vs good intentions",
         "Why good intentions do not pass an ISO 42001 audit, what real evidence looks like, and how to turn everyday AI governance work into records."),
        ("audit-03-strong-vs-weak-evidence", A + "audit-03-strong-versus-weak-evidence-examples.md", "ISO 42001 Audit Evidence: Strong vs Weak Examples", "Strong vs weak evidence examples",
         "Examples of weak, better and strong ISO 42001 audit evidence across the Annex A control areas, from AI policy to third-party relationships."),
        ("audit-04-common-failure-modes", A + "audit-04-common-audit-failure-modes-across-annex-a.md", "ISO 42001 Audit: Common Failure Modes Across Annex A", "Common audit failure modes",
         "Ten common reasons ISO 42001 Annex A controls fall short at audit, from missing owners to outdated documents, with a practical fix for each."),
        ("audit-05-talking-about-controls", A + "audit-05-how-to-talk-about-controls-confidently.md", "ISO 42001 Audit: How to Talk About Controls Confidently", "How to talk about controls confidently",
         "How to explain an ISO 42001 control to an auditor clearly: a simple question framework with worked examples for AI policy and impact assessment."),
    ]),
    ("Responsible AI themes", [
        ("ai-theme-fairness", P + "01-fairness.md", "Fairness in AI and ISO 42001", "Fairness",
         "What fairness means in AI governance and how it relates to ISO/IEC 42001: Annex C objectives, Annex A controls and example evidence."),
        ("ai-theme-transparency", P + "02-transparency.md", "Transparency in AI and ISO 42001", "Transparency",
         "What transparency means in AI governance and how it relates to ISO/IEC 42001: Annex C objectives, Annex A controls and example evidence."),
        ("ai-theme-accountability", P + "03-accountability.md", "Accountability in AI and ISO 42001", "Accountability",
         "What accountability means in AI governance and how it relates to ISO/IEC 42001: Annex C objectives, Annex A controls and example evidence."),
        ("ai-theme-human-oversight", P + "04-human-oversight.md", "Human Oversight in AI and ISO 42001", "Human oversight",
         "What human oversight means in AI governance and how it relates to ISO/IEC 42001, with links to Annex A controls and example evidence."),
        ("ai-theme-privacy", P + "05-privacy.md", "Privacy in AI and ISO 42001", "Privacy",
         "What privacy means in AI governance and how it relates to ISO/IEC 42001: Annex C objectives, Annex A controls and example evidence."),
        ("ai-theme-safety-and-reliability", P + "06-safety-and-reliability.md", "AI Safety and Reliability and ISO 42001", "Safety and reliability",
         "What safety and reliability mean in AI governance and how they relate to ISO/IEC 42001: Annex C objectives, Annex A controls and evidence."),
    ]),
]
PAGES = [(section, *page) for section, pages in SECTIONS for page in pages]
HUB_DESCRIPTION = "Plain-English guides to ISO/IEC 42001: Clauses 4 to 10, all nine Annex A control groups, audit readiness and responsible AI themes. Free, with infographics."
# HTML titles that should not use the default "heading | Visual Guide" pattern.
TITLES = {
    "clause-06-planning": "ISO 42001 Clause 6: Planning and AI Risk Guide",
    "iso-42001-and-the-eu-ai-act": "ISO 42001 and the EU AI Act: Visual Guide",
}
# Pages without their own gallery cards reuse cards from related notes.
RELATED_NOTES = {
    "iso-42001-and-the-eu-ai-act": [
        R + "clause-06-planning.md",
        C + "a-05-assessing-impacts-of-ai-systems.md",
        C + "a-08-information-for-interested-parties.md",
        P + "04-human-oversight.md",
    ],
}

# Sections written for people making cards, not for readers.
DROP = {"Notes for visual treatment"}
RENAME = {"Purpose": "What this covers", "Key points to cover": "Key points", "Sub-clauses": "Sub-clauses explained"}

esc = lambda text: html.escape(text, quote=True)


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"(?<![*\w])\*(?!\s)(.+?)\*(?!\w)", r"<em>\1</em>", text)


def note_lines(path):
    """Return the reader-facing lines of a note, without its title and production notes."""
    lines, dropping = [], False
    for line in (ROOT / path).read_text(encoding="utf-8").splitlines():
        if line.startswith("# ") or line.startswith("*Reference catalogue entry"):
            continue
        if line.startswith("## "):
            dropping = line[3:].strip() in DROP
        if not dropping:
            lines.append(line)
    return lines


def render(lines):
    """Convert the small Markdown subset used in the notes. Returns (html, [(id, heading)])."""
    out, toc, used, i = [], [], set(), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or re.fullmatch(r"-{3,}\s*", line):
            i += 1
        elif line.startswith("```"):
            i += 1
            block = []
            while not lines[i].startswith("```"):
                block.append(lines[i])
                i += 1
            i += 1
            out.append("<pre>" + html.escape("\n".join(block)) + "</pre>")
        elif match := re.match(r"(#{2,4}) (.+)", line):
            level, text = len(match[1]), match[2].strip()
            text = RENAME.get(text, text)
            anchor = slugify(text)
            while anchor in used:
                anchor += "-2"
            used.add(anchor)
            if level == 2:
                toc.append((anchor, text))
            out.append(f'<h{level} id="{anchor}">{inline(text)}</h{level}>')
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([cell.strip() for cell in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[2:]
            table = "".join(f'<th scope="col">{inline(c)}</th>' for c in head)
            rest = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>" for row in body)
            out.append(f'<div class="table-wrap" tabindex="0" role="region" aria-label="Table"><table><thead><tr>{table}</tr></thead><tbody>{rest}</tbody></table></div>')
        elif line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i][1:].strip())
                i += 1
            out.append(f'<p class="notice">{inline(" ".join(quote))}</p>')
        elif re.match(r"(-|\d+\.) ", line):
            ordered = line[0].isdigit()
            pattern = r"\d+\. " if ordered else r"- "
            items = []
            while i < len(lines) and re.match(pattern, lines[i]):
                items.append(re.sub(pattern, "", lines[i], count=1))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(item)}</li>" for item in items) + f"</{tag}>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(#{2,4} |\||>|- |\d+\. |```|-{3,}\s*$)", lines[i]):
                para.append(lines[i].strip())
                i += 1
            if not para:
                raise SystemExit(f"Unsupported Markdown: {line!r}")
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out), toc


def gallery_cards():
    """Map each note to its current gallery cards, in gallery order."""
    text, cards = (ROOT / "index.html").read_text(encoding="utf-8"), {}
    for article in re.findall(r'<article class="topic".*?</article>', text, re.S):
        note = re.search(r"/blob/main/(cards/[^\"]+\.md)", article)
        found = []
        for figure in re.findall(r"<figure class=\"card\".*?</figure>", article, re.S):
            png = re.search(r'data-png="([^"]+)"', figure)[1]
            if "/archive/" in png or "/expanded/" in png or "/about/" in png:
                continue
            image = re.search(r'<img src="([^"]+)" alt="([^"]+)" width="(\d+)" height="(\d+)"', figure)
            label = re.search(r"<figcaption>\s*<span>([^<]+)</span>", figure)[1]
            found.append(dict(png=png, thumb=image[1], alt=html.unescape(image[2]), w=image[3], h=image[4], label=label))
        key = note[1] if note else "none"
        known = {card["png"] for card in cards.get(key, [])}
        cards.setdefault(key, []).extend(card for card in found if card["png"] not in known)
        for card in found:
            if "/annex-a/overview/" in card["png"]:
                cards.setdefault("annex-overview", []).append(card)
    return cards


def controls():
    """Read the individual controls of each Annex A group from its note."""
    groups = []
    for _, slug, note, _, short, _ in PAGES:
        if note and note.startswith(C):
            section = (ROOT / note).read_text(encoding="utf-8").split("## Individual controls in this group")[1].split("\n---")[0]
            groups.append((slug, short, re.findall(r"^- (A\.\d+(?:\.\d+)+) (.+)$", section, re.M)))
    total = sum(len(items) for _, _, items in groups)
    if len(groups) != 9 or total != 38:
        raise SystemExit(f"Expected 38 controls in 9 groups, found {total} in {len(groups)}")
    return groups


def controls_body():
    parts = [
        '<h2 id="how-annex-a-works">How Annex A works</h2>',
        "<p>Annex A of ISO/IEC 42001:2023 is the reference set of controls for an AI management system. It contains <strong>38 controls in nine groups</strong>, numbered A.2 to A.10.</p>",
        '<p>You do not adopt all 38 automatically. Under <a href="clause-06-planning.html">Clause 6.1.3</a>, the organisation decides which controls it needs to treat its AI risks, compares them with Annex A, and records what is included and excluded, with reasons, in the <strong>Statement of Applicability</strong>. Annex B gives implementation guidance for each control.</p>',
    ]
    toc = [("how-annex-a-works", "How Annex A works")]
    for slug, short, items in controls():
        anchor = "a-" + re.match(r"A\.(\d+)", short)[1]
        toc.append((anchor, short))
        rows = "".join(f'<tr><th scope="row">{number}</th><td>{inline(name)}</td></tr>' for number, name in items)
        parts.append(f'<h2 id="{anchor}">{esc(short)}</h2>\n<div class="table-wrap"><table class="controls"><tbody>{rows}</tbody></table></div>\n<p><a href="{slug}.html">Read the guide to {esc(short)}</a></p>')
    return "\n".join(parts), toc


STYLE = """
:root{--bg:#f8f9fa;--text:#1a1a2e;--muted:#333;--card:#fff;--header:#0d1b2a;--nav:#16213e;--link:#1565c0;--line:#e4e8ee;--focus:#f9a825;--soft:#eef3fa}
html[data-theme="dark"]{--bg:#101826;--text:#e8eef7;--muted:#c5d0de;--card:#182338;--header:#08111c;--nav:#0d1728;--link:#90caf9;--line:#2b3b55;--soft:#1b2941}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.65}
a{color:var(--link)}
:focus-visible{outline:3px solid var(--focus);outline-offset:2px}
.skip-link{position:absolute;left:.75rem;top:-3rem;background:#fff;color:#0d1b2a;padding:.5rem .75rem;z-index:10;border-radius:4px}
.skip-link:focus{top:.75rem}
.site-bar{background:var(--header);color:#fff}
.site-bar div{max-width:1100px;margin:0 auto;padding:.8rem 1.25rem;display:flex;flex-wrap:wrap;gap:.5rem 1.2rem;align-items:center}
.site-bar a{color:#fff;text-decoration:none}
.site-bar a:hover{text-decoration:underline}
.site-bar .brand{font-weight:700;margin-right:auto}
.site-bar button{background:transparent;color:#fff;border:1px solid #8b9cb8;padding:.35rem .7rem;border-radius:6px;cursor:pointer;font:inherit;font-size:.9rem}
main{max-width:1100px;margin:0 auto;padding:1.25rem 1.25rem 3rem}
.crumbs{font-size:.88rem;margin-bottom:.9rem;color:var(--muted)}
.crumbs ol{list-style:none;display:flex;flex-wrap:wrap;gap:.35rem}
.crumbs li+li::before{content:"/";margin-right:.35rem;opacity:.6}
h1{font-size:clamp(1.55rem,4vw,2.15rem);line-height:1.2;margin-bottom:.6rem;text-wrap:balance}
.lede{font-size:1.08rem;color:var(--muted);max-width:70ch;margin-bottom:1.2rem}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.9rem;margin-bottom:1.6rem;max-width:820px}
.cards.many{grid-template-columns:repeat(4,minmax(0,1fr));max-width:none}
.cards figure{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:.5rem}
.cards img{display:block;width:100%;height:auto;border-radius:6px}
.cards figcaption{font-size:.85rem;color:var(--muted);padding:.45rem .2rem .1rem}
.layout{display:grid;grid-template-columns:minmax(0,1fr) 250px;gap:2.2rem;align-items:start}
.toc{position:sticky;top:1rem;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:.9rem 1rem;font-size:.92rem}
.toc h2{font-size:.95rem;border:0;margin:0 0 .4rem;padding:0}
.toc ul{list-style:none}
.toc li{margin:.3rem 0;line-height:1.35}
article{max-width:72ch}
article h2,.more h2{font-size:1.35rem;line-height:1.3;border-bottom:3px solid #1565c0;padding-bottom:.3rem;margin:2rem 0 .8rem;scroll-margin-top:1rem}
article h2:first-child{margin-top:0}
article h3{font-size:1.12rem;color:var(--link);margin:1.5rem 0 .4rem;scroll-margin-top:1rem}
article h4{margin:1.1rem 0 .3rem}
article p{margin-bottom:.8rem}
article ul,article ol{margin:0 0 1rem 1.3rem}
article li{margin:.25rem 0}
pre{white-space:pre-wrap;background:var(--soft);border-radius:8px;padding:.8rem 1rem;margin-bottom:1rem}
.notice{background:var(--soft);border-left:4px solid #1565c0;border-radius:4px;padding:.7rem .9rem}
.table-wrap{overflow-x:auto;margin-bottom:1.1rem}
table{border-collapse:collapse;width:100%;font-size:.95rem;background:var(--card)}
th,td{border:1px solid var(--line);padding:.5rem .65rem;text-align:left;vertical-align:top}
thead th{background:var(--soft)}
.controls th{width:6rem;white-space:nowrap}
.source{font-size:.92rem;color:var(--muted);border-top:1px solid var(--line);padding-top:.9rem;margin-top:2rem}
.pager{display:flex;flex-wrap:wrap;gap:.8rem;margin:2rem 0}
.pager a{flex:1 1 220px;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:.7rem .9rem;text-decoration:none}
.pager a:hover{border-color:var(--link)}
.pager span{display:block;font-size:.82rem;color:var(--muted)}
.pager .next{text-align:right}
.more ul{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:.4rem 1.2rem}
footer{background:var(--header);color:#c9d1d9;font-size:.9rem;padding:1.6rem 1.25rem;text-align:center}
footer p{max-width:760px;margin:0 auto .5rem}
footer a{color:#90caf9}
@media(max-width:860px){.layout{grid-template-columns:minmax(0,1fr)}.toc{position:static;order:-1}.cards.many{grid-template-columns:repeat(2,minmax(0,1fr))}}
""".strip()

THEME_HEAD = """<script>try{document.documentElement.dataset.theme=localStorage.getItem("iso42001-theme")||"light"}catch(e){}</script>"""
THEME_FOOT = """<script>
(function(){var b=document.getElementById("theme-toggle"),d=document.documentElement;
function label(){var on=d.dataset.theme==="dark";b.textContent=on?"Light mode":"Dark mode";b.setAttribute("aria-pressed",on)}
label();b.addEventListener("click",function(){d.dataset.theme=d.dataset.theme==="dark"?"light":"dark";label();try{localStorage.setItem("iso42001-theme",d.dataset.theme)}catch(e){}});})();
</script>"""


def shell(slug, title, heading, description, crumbs, content, schema, image, size=(1200, 630)):
    url = SITE + "topics/" + ("" if slug == "index" else slug + ".html")
    _, updated = page_dates(slug)
    day = date.fromisoformat(updated)
    updated_text = f"{day.day} {day:%B %Y}"
    page_title = title
    social = SITE + image
    trail = [("Gallery", "../", SITE)] + crumbs
    nav = "".join(f'<li><a href="{href}">{esc(name)}</a></li>' for name, href, _ in trail)
    nav += f'<li aria-current="page">{esc(heading)}</li>'
    items = [(name, full) for name, _, full in trail] + [(heading, url)]
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n, "name": name, "item": full} for n, (name, full) in enumerate(items, 1)]}]
    if schema:
        graph.extend(schema)
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<!-- Generated by scripts/build_topic_pages.py. Edit the Markdown note or the script, not this file. -->
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(page_title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="author" content="Nelson Ambrose">
<meta name="robots" content="max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="../favicon.svg">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(heading)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{social}">
<meta property="og:image:width" content="{size[0]}">
<meta property="og:image:height" content="{size[1]}">
<meta property="og:site_name" content="ISO 42001 Visual Library">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
{THEME_HEAD}
<script type="application/ld+json">
{data}
</script>
<style>
{STYLE}
</style>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-bar"><div>
<a class="brand" href="../">ISO 42001 Visual Library</a>
<a href="../">Card gallery</a>
<a href="./">All topics</a>
<a href="{REPO}">Star on GitHub</a>
<button type="button" id="theme-toggle" aria-pressed="false">Dark mode</button>
</div></header>
<main id="main">
<nav class="crumbs" aria-label="Breadcrumb"><ol>{nav}</ol></nav>
{content}
</main>
<footer>
<p>ISO 42001 Visual Library by <a href="https://www.linkedin.com/in/nelson-ambrose/" rel="author">Nelson Ambrose</a>. <a href="{REPO}/blob/main/LICENSE.md">MIT Licence</a>. ISO/IEC 42001 text remains copyright of ISO.</p>
<p>Independent learning resource. Not affiliated with or endorsed by ISO, IEC, or any certification body.</p>
<p>Last updated: <time datetime="{updated}">{updated_text}</time></p>
</footer>
{THEME_FOOT}
</body>
</html>
"""


def topic_page(index, cards):
    section, slug, note, heading, short, description = PAGES[index]
    body, toc = render(note_lines(note)) if note else controls_body()
    images = cards.get(note, []) if note else cards["annex-overview"]
    if not images and slug in RELATED_NOTES:
        seen = set()
        for related in RELATED_NOTES[slug]:
            for card in cards.get(related, []):
                if card["png"] not in seen:
                    images.append(card)
                    seen.add(card["png"])
    images = sorted(images, key=lambda card: "/simple/" in card["png"])  # Full infographics first.
    if not images:
        raise SystemExit(f"No gallery cards found for {slug}")
    figures = "\n".join(
        f'<figure><a href="../{c["png"]}"><img src="../{c["thumb"]}" alt="{esc(c["alt"])}" width="{c["w"]}" height="{c["h"]}"{"" if n < 2 else " loading=" + chr(34) + "lazy" + chr(34)}></a><figcaption>{esc(c["label"])}</figcaption></figure>'
        for n, c in enumerate(images))
    contents = "".join(f'<li><a href="#{anchor}">{inline(text)}</a></li>' for anchor, text in toc)
    pager = ""
    if index:
        pager += f'<a class="prev" href="{PAGES[index - 1][1]}.html"><span>Previous</span>{esc(PAGES[index - 1][4])}</a>'
    if index + 1 < len(PAGES):
        pager += f'<a class="next" href="{PAGES[index + 1][1]}.html"><span>Next</span>{esc(PAGES[index + 1][4])}</a>'
    siblings = "".join(f'<li><a href="{p[1]}.html">{esc(p[4])}</a></li>' for p in PAGES if p[0] == section and p[1] != slug)
    source = f' The <a href="{REPO}/blob/main/{note}">source note</a> is on GitHub.' if note else ""
    content = f"""<h1>{esc(heading)}</h1>
<p class="lede">{esc(description)}</p>
<div class="cards{" many" if len(images) > 2 else ""}">
{figures}
</div>
<div class="layout">
<article>
{body}
<p class="source">{("This guide is a study aid. It is not legal advice, and it is not a substitute for the official ISO/IEC 42001 standard or the official EU AI Act text." if slug == "iso-42001-and-the-eu-ai-act" else "This guide explains ISO/IEC 42001:2023 in the author's own words. For exact wording and requirements, consult the official standard. The humorous cards exaggerate on purpose, to help you remember the idea.")}{source}</p>
</article>
<nav class="toc" aria-labelledby="toc-title"><h2 id="toc-title">On this page</h2><ul>{contents}</ul></nav>
</div>
<nav class="pager" aria-label="Previous and next topic">{pager}</nav>
<nav class="more" aria-labelledby="more-title"><h2 id="more-title">More: {esc(section)}</h2><ul>{siblings}</ul></nav>"""
    url = f"{SITE}topics/{slug}.html"
    author = {"@type": "Person", "name": "Nelson Ambrose", "url": "https://www.linkedin.com/in/nelson-ambrose/"}
    published, modified = page_dates(slug)
    schema = [{
        "@type": ["Article", "LearningResource"], "headline": heading, "description": description,
        "url": url, "mainEntityOfPage": url, "inLanguage": "en-GB", "isAccessibleForFree": True,
        "datePublished": published, "dateModified": modified, "license": "https://opensource.org/licenses/MIT",
        "about": "ISO/IEC 42001:2023", "image": [SITE + c["png"] for c in images],
        "author": author,
    }]
    # Google matches licence details by image address, so use the WebP files the page shows.
    schema += [image_metadata(c) for c in images]
    crumbs = [("Topics", "./", SITE + "topics/")]
    return shell(slug, TITLES.get(slug, f"{heading} | Visual Guide"), heading, description, crumbs, content, schema, f"topics/social/{slug}.jpg"), images


def image_metadata(c):
    return {
        "@type": "ImageObject", "contentUrl": SITE + c["thumb"], "name": c["alt"],
        "license": "https://opensource.org/licenses/MIT", "acquireLicensePage": f"{REPO}/blob/main/LICENSE.md",
        "creator": {"@type": "Person", "name": "Nelson Ambrose"}, "creditText": "Nelson Ambrose, ISO 42001 Visual Library",
        "copyrightNotice": "Copyright (c) 2026 Nelson Ambrose",
    }


def gallery_licences(cards):
    """Emit one licence per current card, even when several guides use it."""
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    start, end = "<!-- Card licences: start -->", "<!-- Card licences: end -->"
    if page.count(start) != 1 or page.count(end) != 1 or page.index(start) >= page.index(end):
        raise SystemExit("Check card licence markers in index.html")
    graph = {"@context": "https://schema.org", "@graph": [
        image_metadata(card) for card in cards.values()
    ]}
    data = json.dumps(graph, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = f'\n  <script type="application/ld+json">\n  {data}\n  </script>\n  '
    return page.split(start)[0] + start + block + end + page.split(end)[1]


def hub_page():
    parts = []
    for section, pages in SECTIONS:
        items = "".join(f'<li><a href="{p[0]}.html">{esc(p[3])}</a></li>' for p in pages)
        parts.append(f'<section class="more"><h2>{esc(section)}</h2><ul>{items}</ul></section>')
    content = f'<h1>ISO 42001 Topics</h1>\n<p class="lede">{esc(HUB_DESCRIPTION)}</p>\n' + "\n".join(parts)
    return shell("index", "ISO 42001 Topics: Clauses, Controls and Audit Guides", "ISO 42001 Topics", HUB_DESCRIPTION, [], content, None, "cards/banner/iso-42001-visual-library-banner.jpg", (1500, 680))


def sitemap(entries):
    text = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    text = re.sub(r"\n*  " + re.escape(START) + ".*?" + re.escape(END), "", text, flags=re.S)
    urls = []
    for slug, images in entries.items():
        name = "" if slug == "index" else slug + ".html"
        urls.extend(["  <url>", f"    <loc>{SITE}topics/{name}</loc>",
                     f"    <lastmod>{page_dates(slug)[1]}</lastmod>"])
        for card in images:
            urls.append(f'    <image:image><image:loc>{SITE}{esc(card["png"])}</image:loc></image:image>')
        urls.append("  </url>")
    urls = "\n".join(urls)
    return re.sub(r"\s*</urlset>\s*$", lambda _: f"\n\n  {START}\n{urls}\n  {END}\n\n</urlset>\n", text)


def build():
    cards, files, used = gallery_cards(), {}, {}
    entries = {"index": []}
    unknown = (PUBLISHED.keys() | MODIFIED.keys()) - {"index"} - {p[1] for p in PAGES}
    if unknown:
        raise SystemExit(f"Unknown topic dates: {unknown}")
    for index, page in enumerate(PAGES):
        files[OUT / f"{page[1]}.html"], images = topic_page(index, cards)
        entries[page[1]] = images
        for card in images:
            used.setdefault(card["png"], card)
        if len(page[5]) > 160:
            raise SystemExit(f"Description too long ({len(page[5])}): {page[1]}")
    notes = {page[2] for page in PAGES if page[2]}
    published = {p.relative_to(ROOT).as_posix() for p in (ROOT / "cards").rglob("*.md") if "reference" in p.parts and p.name != "README.md"}
    if notes != published:
        raise SystemExit(f"Notes without a topic page, or the reverse: {notes ^ published}")
    files[OUT / "index.html"] = hub_page()
    files[ROOT / "sitemap.xml"] = sitemap(entries)
    files[ROOT / "index.html"] = gallery_licences(used)
    return files, used


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the saved pages are stale")
    args = parser.parse_args()
    files, used = build()
    extra = set(OUT.glob("*.html")) - set(files)
    missing = [p[1] for p in PAGES if not (OUT / "social" / f"{p[1]}.jpg").exists()]
    if args.check:
        stale = [p.name for p, text in files.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        if stale or extra or missing:
            raise SystemExit(f"Run python3 scripts/build_topic_pages.py. Stale: {stale} Unexpected: {[p.name for p in extra]} No social image: {missing}")
    else:
        OUT.mkdir(exist_ok=True)
        for path in extra:
            path.unlink()
        for path, text in files.items():
            path.write_text(text, encoding="utf-8")
        if missing:
            print("Social images missing. Run python3 scripts/build_social_images.py for:", ", ".join(missing))
    print(f"{len(PAGES) + 1} topic pages use {len(used)} cards.")
