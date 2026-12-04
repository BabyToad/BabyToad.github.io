---
layout: project
title: "SRD Framework"
description: "A multi-system tabletop RPG reference built for humans in a browser and agents over HTTP: six searchable libraries, price ledgers, campaign maps, scan-checked rulebooks, a character burner and seeded random tables."
status: released
tags: [astro, ttrpg, adnd, stars-without-number, wwn, cwn, burning-wheel, agents, web-dev]
thumbnail: /assets/images/projects/srd-framework-thumb.png
image: /assets/images/projects/srd-framework-thumb.png
show_thumbnail: false
demo_url: https://srd.allknivesnobagel.com
last_modified_at: 2026-12-04
date: 2026-03-29
featured: true
featured_order: 3
---

<div class="project-intro">
    <p>One reference site at <a href="https://srd.allknivesnobagel.com">srd.allknivesnobagel.com</a> for the six libraries my tables play from: Stars Without Number (The Golden Triangle), Throne and Wheel, Worlds Without Number, Cities Without Number, Burning Wheel and AD&amp;D 2nd Edition. Searchable, static, packed with table tools, and readable by AI agents over plain HTTP.</p>
</div>

{% include responsive-image.html src="/assets/images/projects/srd-framework-shelf.jpg" class="project-screenshot" alt="The SRD Framework hub shelf in dark mode, showing cards for The Golden Triangle and Throne and Wheel with painted artwork, section counts and linked tools" %}

*The hub shelf: six libraries, each with its own painted hero art, accent palette and table tools.*

## Six libraries, one grammar

Rules for a campaign end up scattered across rulebooks, house-rule documents and half-remembered rulings. The SRD Framework puts each library in one place as clean markdown, rendered with [Astro](https://astro.build/) and searched client-side with [Pagefind](https://pagefind.app/). No server is needed to read a rule.

After an architecture rebuild, one typed registry (`systems.ts`) governs the whole site: content collections, hub cards, search indexes and tool links all derive from it, while the edge password gate keeps a literal system list checked against the registry by tests. A single token stylesheet gives every library its own accent family — terracotta for the Golden Triangle, lacquer gold and vermilion for Throne and Wheel, steel for WWN, amber for CWN, the Gold Edition cover palette for Burning Wheel, oxblood for AD&D 2E — while layout, typography and keyboard navigation stay identical across all six.

{% include responsive-image.html src="/assets/images/projects/srd-framework-reading.jpg" class="project-screenshot" alt="The Golden Triangle Combat Rules page in light mode, showing the left navigation sidebar, Ctrl+K search bar, a .MD Markdown link above the title, and collapsible tables" %}

*A public Golden Triangle page in light mode: shared reading chrome and a one-click `.MD` sibling right above the heading.*

## Tools for the table

Beyond the text, the site carries sixteen tools built for live play and session prep:

- **Ledgers and databases:** searchable price ledgers for Twelve Warlords (517 Riverlands wares with coin-purse affordability and a loadout builder) and Old-School Essentials, a Gear & Chrome ledger for Cities Without Number tracking Encumbrance and System Strain, and a multi-tradition Spell Database.
- **Seeded generators:** WWN and Twelve Warlords treasure generators, CWN Mission and Street generators, and a CWN Program Builder that checks legal Verb + Subject pairings. Anything random takes a seed and reports it, so a result can be cited and re-rolled.
- **Campaign maps and vignettes:** the Nusantara orbital star map for the Golden Triangle, the Tien Registry survey map (38 clickable locations), **The Strait** for CWN (eighteen districts cut into turfs along real streets with a faction-control overlay), a fourteen-track campaign mixtape, and **The Lantern** — a walkable 3D Gaussian-splat monsoon teahouse where players can sit down and play *The Climb* against two regulars.

{% include responsive-image.html src="/assets/images/projects/srd-framework-economics.jpg" class="project-screenshot" alt="Economics — Twelve Warlords price ledger in dark mode, with category filter tabs, search box, copper and silver costs, a purse field and a loadout panel" %}

*The Riverlands price ledger for Twelve Warlords: set a character's coin purse to see what they can afford and tally a kit on the fly.*

{% include responsive-image.html src="/assets/images/projects/srd-framework-strait.jpg" class="project-screenshot" alt="The Strait cyberpunk campaign map in amber on charcoal, showing numbered districts, concession turfs and street geometry" %}

*The Strait: the Cities Without Number campaign city as an interactive concession survey, zoomable to building level with a faction-control view.*

## Burning Wheel: scan-checked books and a rules map

The newest library sits behind the password gate for private table use and pushes the framework well past markdown notes:

- **Gold Edition & Codex chapter readers:** 602 Gold Edition pages (52 chapters — 601 scan-checked pages plus one editorial play-aid directory) and 561 Codex leaves (76 sections, each visually checked against its scan, with flagged leaves getting a fresh transcription and a second independent comparison). Both include vector-restored diagrams, copyable folio citations, saved reading places and isolated per-system search. The private volumes live as encrypted release bundles restored only during gated production builds.
- **Rules map:** 1,196 source-checked Gold procedures mapped across the book's three concentric rings (*Hub & Spokes*, *Character Burner & Lists*, *Rim & Appendices*), tracing exceptions, follow-up rulings and 45 sheet placements linked directly to controls on the custom Roll20 character sheet.
- **Beginner's Luck & Roll20 sheet:** an embedded Burning Wheel Gold character burner (decision-tree "loom", live math breakdowns, one-click Roll20 export, and a `window.burner` API for agents) alongside the custom Roll20 sheet and setup files.

{% include responsive-image.html src="/assets/images/projects/srd-framework-bw-rules-map.jpg" class="project-screenshot" alt="Burning Wheel Gold rules map in light mode, showing a three-ring circular diagram of the book next to an advancement procedure card with linked exceptions" %}

*The Burning Wheel Gold rules map: 1,196 procedures placed on the book's three rings, with exceptions and downstream rulings linked across chapters.*

## Built for agents too

Any model with an HTTP fetch tool can read the rules and roll on the tables directly:

- Every reference entry and book chapter has a markdown sibling. Append `.md` to its URL, or send `Accept: text/markdown`, and you get the source instead of the HTML at roughly a tenth of the tokens.
- `/llms.txt` indexes the libraries, tools, API and conventions; `/llms-full.txt` carries the public system in one file; `/burning-wheel/burner/llms.txt` documents the character burner's scriptable surface.
- The seeded random-table API at `/api/roll/` is described in `/openapi.json` and answers 4xx errors with instructions for what to do next.
- Gated libraries serve a login page that explains how an agent authenticates, expiring access invitations, and a manifest whose links already carry the caller's token, for harnesses that can follow links but not build URLs.

## Ask the Archives, retired

The first version of this project was an AD&D 2E SRD with "Ask the Archives", a tool-using Claude agent that answered rules questions by searching the books rather than reciting training data. It worked, and it taught me how to make an AI answer verifiable. It was removed in June 2026: the cost per question was real, and once the site itself was agent-readable, any model with a fetch tool could do the same lookup without a bespoke endpoint. The write-up survives in the [blog post](/blog/ask-the-archives/).

## Technical Details

- **Astro 5** static site on Vercel at `srd.allknivesnobagel.com`, with edge middleware for password gating, expiring invitations and Markdown content negotiation
- **Pagefind** for client-side full-text search, with isolated search bundles for gated volumes
- Content synced from my Obsidian vault with wiki-links resolved at sync time and a redaction guard that blocks campaign secrets from published surfaces
- Encrypted release bundles for private scan-checked rulebooks, restored only during gated production builds
- Seeded random tables served to both pages and `/api/roll/`; price and gear ledgers load their own JSON data
- In-page feedback form on every page (and from the Burning Wheel tools) filing GitHub issues directly
- Five libraries (Throne and Wheel, WWN, CWN, Burning Wheel, AD&D 2E) sit behind a password for friends; The Golden Triangle and OSE Economics are public

<p><small>The December 2026 update to this page was drafted by Gemini and has not yet been rewritten by Jonas.</small></p>
