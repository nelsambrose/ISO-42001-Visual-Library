# Project Context

This file provides context for AI assistants and contributors
working with this repository.

---

## What this project is

This is a visual learning library for ISO/IEC 42001:2023,
the international standard for AI Management Systems (AIMS).
It contains reference material and infographic cards created
to help people learn, understand and retain the standard.

It is not a code project. It is an image library with
supporting documentation.

---

## Who built it and why

Built by Nelson Ambrose.

The library was built because high quality visual resources
for ISO 42001 do not exist publicly. Most available materials
are either too dense, too shallow, or designed for people
who already know the standard.

---

## Design philosophy

Multiple card layers per topic:

**Reference catalogue:** Neutral source facts, key messages,
definitions and reusable base material. This is the canonical
content source for each topic.

**Funny infographic cards:** Humorous visual versions based on
the matching reference topic. They should be memorable and
engaging without distorting the facts.

**Professional infographic cards:** Polished, business-ready
visual versions based on the matching reference topic.
They should be suitable for briefings, audit preparation and
professional sharing.

**Simple memory cards (Professional + Funny):** Minimal cards
that use one strong visual hook to help people remember the
clause number and core keyword. Stored in `cards/professional/simple/`
and `cards/funny/simple/`.

The multi-layer approach is deliberate. How you learn something,
how you recall it quickly, and how you look it up later are
different problems that need different solutions.

The four Annex A domains used in this library (Governance,
Organisation, Operation and Relationships) are the author's
own teaching groupings, not official ISO groupings.

The six AI principles and their links to Annex C objectives and Annex A
controls are also the author’s teaching choices. Distinguish control
summaries from implementation examples and sample evidence.

---

## Folder structure
ISO-42001-Visual-Library/
│
├── README.md
├── CHANGELOG.md
├── CONTEXT.md
├── index.html
├── sitemap.xml
├── fonts/ (headline font for the gallery, with its licence)
├── topics/ (generated web page per topic, plus social/ preview images)
├── scripts/ (search index, topic pages, thumbnails, website folder and release ZIPs)
│
└── cards/
    ├── annex-a/
    │   ├── overview/
    │   ├── domain/ (professional/ + funny/)
    │   ├── control/ (professional/ + funny/)
    │   └── reference/
    │       ├── domain/
    │       └── control/
    ├── audit/ (reference/ + professional/ + funny/)
    ├── ai-principles/ (reference/ + professional/ + funny/)
    ├── about/
    ├── banner/
    ├── reference/
    ├── professional/
    │   ├── *.png (main infographic cards)
    │   └── simple/ (clause-04-....png etc.)
    ├── funny/
    │   ├── *.png (main infographic cards)
    │   ├── simple/ (clause-04-....png etc.)
    │   └── expanded/
    ├── archive/
    └── thumbnails/ (600px WebP previews used by README.md and the gallery; generated from the PNGs)

---

## File naming conventions

Use lowercase kebab-case slugs. Use the same basename across layers:

```text
cards/reference/clause-04-context-of-the-organisation.md
cards/professional/iso-42001-clause-04-context-of-the-organisation-professional-infographic.png
cards/professional/simple/iso-42001-clause-04-context-of-the-organisation-professional-simple-memory-card.png
cards/funny/iso-42001-clause-04-context-of-the-organisation-humorous-infographic.png
```

---

## Image standards

All images are PNG format, portrait orientation unless
otherwise specified. Landscape images are used only for
GitHub banner or header purposes.

Reference catalogue entries: neutral, factual and reusable.
They should contain source facts, definitions, key messages and
any notes needed to generate matching visual versions.

Humorous cards use satire, exaggeration, fictional roles and visual
metaphors to make a governance concept memorable. Playful titles and
selective coverage are intentional. Ask whether someone remembering
the joke would remember the right concept. Check factual explanations,
official numbers and memory hooks for misleading claims. Preserve the
joke and leave detailed qualifications to the professional card and notes.

Memory cards emphasise recall. Check that the visual cue evokes the
right clause without requiring a complete list of subclauses.

Professional infographic cards: polished, restrained and suitable
for sharing with colleagues, auditors and senior stakeholders.

---

## Content accuracy

Published cards must be verified for accuracy against
ISO/IEC 42001:2023. If adding new cards, accuracy
must be verified before committing.

Key accuracy principles:
- Sub-clause numbers must be correct
- Check factual claims against the standard and distinguish examples from requirements
- No invented requirements or controls
- Distinguish deliberate exaggeration from a factual claim about an ISO requirement
- Annex A is normative. Organisations must consider it, select controls needed to treat AI risks, and justify inclusions and exclusions in the Statement of Applicability
- A.2 to A.10 are nine control groups covering 38 individual controls

---

## Image source files

Image source files are not provided by design. This is a finished
visual asset library for direct use in learning, presentations, and
sharing.

---

## Current status

The library is public and actively maintained. Assets are
free to use under the MIT Licence for personal learning, training,
and sharing online.

The repo currently contains project documentation, reference catalogue
entries, funny and professional infographic cards for the overview and
Clauses 4 to 10, Annex A overview and domain image sets, Annex A control
cards, an Audit Readiness mini-deck (audit-01 to audit-05, professional
and funny), AI Principles cards, expanded humorous clause cards, an
author overview card, and archive variants.

Card counts:
- 80 current cards
- 14 archive variants
- 7 expanded humorous clause cards
- 1 author overview
- 102 PNG card images in total
- 33 written reference notes

The repo is actively maintained and growing.
See CHANGELOG.md for current contents and planned additions.

---

## Gallery search

The Markdown reference notes are the source for full-text search.
After editing a note, run `python3 scripts/build_search_index.py` from the
repository root and include the updated `search-index.js` with the note.
Run `python3 scripts/build_search_index.py --check` to check for stale
content or unlinked notes. For a guide without a card, add its note path as
`data-guide-note` on its gallery link so it can appear in the results.
The script uses the Python standard library.

## Topic pages

`topics/*.html` and the topic entries in `sitemap.xml`, plus the card licence
block in `index.html`, are generated from the
Markdown reference notes and the gallery cards. Do not edit them by hand.
After editing a note, or a card entry in `index.html`, run
`python3 scripts/build_topic_pages.py` and include the updated pages.
Page titles and descriptions are listed at the top of that script. For substantive changes, set
`MODIFIED` for the affected slugs only (`index` for the topic directory).
Set `PUBLISHED` for each new guide. Use YYYY-MM-DD and keep the original
batch dates fixed. Include the regenerated sitemap and gallery when changed.
`python3 scripts/build_social_images.py` rebuilds the sharing images. It needs
Pillow and the Inter font, and is only needed when a title or its cards change.

## Working with this repo

If you are an AI assistant helping with this project:

- Do not modify or regenerate the existing flat PNG card artwork or banner image unless instructed
- Generating WebP preview thumbnails from the existing PNGs is allowed
- Do not rename existing files without instruction
- When adding new entries to CHANGELOG.md, follow the
  existing format exactly
- When updating README.md card tables, keep the formatting
  consistent: show professional cards as WebP thumbnails from
  `cards/thumbnails/` linking to the full-size PNG, and link to
  humorous versions as text (the GitHub Pages gallery shows all cards)
- Keep the documented `cards/annex-a/`, `cards/annex-a/reference/`,
  `cards/audit/`, `cards/ai-principles/`, `cards/about/`, `cards/banner/`,
  `cards/archive/`, `cards/reference/`, `cards/funny/`,
  `cards/professional/`, and `cards/thumbnails/` structure unless instructed otherwise
- The content is ISO 42001 specific: do not introduce
  content from other frameworks without instruction
