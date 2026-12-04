---
layout: project
title: "SRD Framework"
description: "A multi-system tabletop RPG reference built for humans in a browser and agents over HTTP: six searchable SRDs, price ledgers, campaign maps, scan-checked rulebooks, a character burner and seeded random tables."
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
    <p>One reference site at <a href="https://srd.allknivesnobagel.com">srd.allknivesnobagel.com</a> for the six systems my tables play: Stars Without Number (The Golden Triangle), Throne and Wheel, Worlds Without Number, Cities Without Number, Burning Wheel and AD&amp;D 2nd Edition. Searchable, static, packed with table tools, and deliberately readable by AI agents as well as people.</p>
</div>

{% include responsive-image.html src="/assets/images/projects/srd-framework-shelf.jpg" alt="The SRD Framework hub shelf showing The Golden Triangle and Throne and Wheel with their painted hero art, section counts and linked table tools" %}

*The hub shelf: six libraries, each with its own painted hero art, accent palette, navigation and table tools.*

## Six systems, one grammar

Rules for a campaign end up scattered across rulebooks, house-rule documents and half-remembered rulings. The SRD Framework puts each system in one place as clean markdown, rendered with [Astro](https://astro.build/) and searched client-side with [Pagefind](https://pagefind.app/). No server is needed to read a rule.

After an architecture rebuild, one typed registry (`systems.ts`) governs the whole site: content collections, hub cards, search indexes, tool links and the edge password gate all derive from it. A single token stylesheet gives every system its own accent family — terracotta for the Golden Triangle, lacquer gold and vermilion for Throne and Wheel, steel for WWN, amber for CWN, the Gold Edition cover palette for Burning Wheel, oxblood for AD&D 2E — while layout, typography and keyboard navigation stay identical across all six.

{% include responsive-image.html src="/assets/images/projects/srd-framework-reading.jpg" alt="A Golden Triangle combat rules page in light mode, showing the system switcher, Ctrl+K search, collapsible tables and a .MD Markdown link above the heading" %}

*A public Golden Triangle page in light mode: shared sidebar, `Ctrl+K` search, collapsible sections and the `.MD` sibling button right above the title.*

## Tools for the table

Beyond the text, the site carries sixteen tools built for live play and session prep:

- **Ledgers and databases:** searchable price ledgers for Twelve Warlords (517 Riverlands wares with coin-purse affordability and a loadout builder) and Old-School Essentials, a Gear & Chrome ledger for Cities Without Number tracking Encumbrance and System Strain, and a multi-tradition Spell Database.
- **Seeded generators:** WWN and Twelve Warlords treasure generators, CWN Mission and Street generators, and a CWN Program Builder that checks legal Verb + Subject pairings. Anything random takes a seed and reports it, so a result can be cited and re-rolled.
- **Campaign maps and vignettes:** the Nusantara orbital star map for the Golden Triangle, the Tien Registry survey map (38 clickable locations), **The Strait** for CWN (eighteen districts cut into turfs along real streets with a faction-control overlay), a fourteen-track campaign mixtape, and **The Lantern** — a walkable 3D Gaussian-splat monsoon teahouse where players can sit down and play *The Climb* against two regulars.

{% include responsive-image.html src="/assets/images/projects/srd-framework-economics.jpg" alt="Economics — Twelve Warlords price ledger in dark mode, with category tabs, search, copper and silver prices, coin-purse affordability and a loadout panel" %}

*The Riverlands price ledger for Twelve Warlords: live filtering, coin-purse affordability and a running loadout tally.*

{% include responsive-image.html src="/assets/images/projects/srd-framework-strait.jpg" alt="The Strait interactive cyberpunk campaign map showing numbered districts, concession turfs and streets in amber on charcoal" %}

*The Strait: the Cities Without Number campaign city as an interactive concession survey, zoomable to building level.*

## Burning Wheel: scan-checked books and a rules map

The newest library sits behind the password gate for private table use and pushes the framework well past markdown notes:

- **Gold Edition & Codex chapter readers:** 602 Gold Edition pages (52 chapters) and 561 Codex leaves (76 sections), transcribed and independently proofed against original scans with vector-restored diagrams, copyable folio citations, saved reading places and isolated per-system search. The private books live as encrypted release bundles restored only during gated production builds.
- **Rules map:** over 850 source-checked Gold procedures mapped across the book's three concentric rings (*Hub & Spokes*, *Character Burner & Lists*, *Rim & Appendices*), tracing exceptions, downstream rulings and where each rule lives on the Roll20 character sheet.
- **Beginner's Luck & Roll20 sheet:** an embedded Burning Wheel Gold character burner (decision-tree "loom", live math breakdowns, one-click Roll20 export, and a `window.burner` API for agents) alongside the custom Roll20 sheet and setup files.

{% include responsive-image.html src="/assets/images/projects/srd-framework-bw-rules-map.jpg" alt="Burning Wheel Gold rules map in light mode, showing a three-ring circular diagram of the book alongside a structured procedure card with exceptions" %}

*The Burning Wheel Gold rules map: procedures placed on the book's three rings, with exceptions and follow-up rulings linked directly.*

## Built for agents too

The part I care most about is that the site is a first-class citizen for language models, not an afterthought:

- Every content page and book chapter has a markdown sibling. Append `.md` to any page URL, or send `Accept: text/markdown`, and you get the source instead of the HTML at roughly a tenth of the tokens.
- `/llms.txt` indexes the systems, tools, API and conventions; `/llms-full.txt` carries the public systems in one file; `/burning-wheel/burner/llms.txt` documents the character burner's scriptable surface.
- The random-table API is described in `/openapi.json` and answers 4xx errors with instructions for what to do next.
- Gated systems serve a login page that explains how an agent authenticates, expiring access invitations, and a manifest whose links already carry the caller's token, for harnesses that can follow links but not build URLs.

## Ask the Archives, retired

The first version of this project was an AD&D 2E SRD with "Ask the Archives", a tool-using Claude agent that answered rules questions by searching the books rather than reciting training data. It worked, and it taught me how to make an AI answer verifiable. It was removed in June 2026: the cost per question was real, and once the site itself was agent-readable, any model with a fetch tool could do the same lookup without a bespoke endpoint. The write-up survives in the [blog post](/blog/ask-the-archives/).

## Technical Details

- **Astro 5** static site on Vercel at `srd.allknivesnobagel.com`, with edge middleware for password gating, expiring invitations and Markdown content negotiation
- **Pagefind** for client-side full-text search, with isolated search bundles for gated volumes
- Content synced from my Obsidian vault with wiki-links resolved at sync time and a redaction guard that blocks campaign secrets from published surfaces
- Encrypted release bundles for private scan-checked rulebooks, restored only during gated production builds
- Seeded random tables and price ledgers as JSON, served both to pages and to the API
- In-page feedback form on every page (and from the Burning Wheel tools) filing GitHub issues directly
- Five systems (Throne and Wheel, WWN, CWN, Burning Wheel, AD&D 2E) sit behind a password for friends; The Golden Triangle and OSE Economics are public

<p><small>The December 2026 update to this page was drafted by Gemini and has not yet been rewritten by Jonas.</small></p>
