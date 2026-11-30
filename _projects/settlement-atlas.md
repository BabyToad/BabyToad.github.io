---
layout: project
title: settlement-atlas
description: "Painted-atlas maps of towns, villages and battle sites for tabletop games, drawn at true scale by code and exported for Roll20. You describe the place; your coding agent builds it, looks at it, fixes it and hands you the map."
status: released
tags: [ttrpg, roll20, procedural-generation, maps, ai, agents, benchmarking]
thumbnail: /assets/images/projects/settlement-atlas-thumb.jpg
image: /assets/images/projects/settlement-atlas-thumb.jpg
show_thumbnail: false
github_url: https://github.com/BabyToad/settlement-atlas
show_repo: true
date: 2026-11-30
last_modified_at: 2026-11-30
---

<div class="project-intro">
    <p>Maps of places for tabletop games, drawn by code at true scale: towns, hamlets, landings, ruins, river valleys and 5 ft battle maps. You describe the place to your coding agent. It writes the place, renders it, looks at what it drew, fixes it, and hands you the map with a Roll20 file.</p>
</div>

**[Get it on GitHub](https://github.com/BabyToad/settlement-atlas)** · **[Benchmark gallery](https://github.com/BabyToad/settlement-atlas/blob/main/bench/RESULTS.md)**

{% include responsive-image.html src="/assets/images/projects/settlement-atlas-town.jpg" alt="Willow Ford, a river town with a stone bridge, a market, a temple on a knoll, a wharf, a mill on the brook and fields all round" %}

*Willow Ford, the example town: 1.2 by 1 km at 20 m squares, about 250 houses.*

## Where it came from

I draw the maps for my campaign with a small Node pipeline: every house is placed by code at its real size, houses face their roads, fields follow the land, streams wander. My players liked the maps and wanted to make their own. So the pipeline became a package you can give to your own coding agent, with a skill that teaches it how to work. Claude Code and Codex pick it up from the repository by themselves.

## One place, three views

A place is written once, in metres: the river, the roads, the ground, every building. A map is a frame onto that world at some scale. Because each view reads the same world, the house on the town map is the same house on the battle map.

{% include responsive-image.html src="/assets/images/projects/settlement-atlas-bridge-foot.jpg" alt="Battle map of the bridge foot at 5 ft squares: the stone bridge with its flagstones, a paved bridgehead, river stairs, moored boats, houses on both sides of the road" %}

*The bridge foot at 5 ft squares, 48 by 32 squares: the same houses, plus the close detail a battle map needs.*

{% include responsive-image.html src="/assets/images/projects/settlement-atlas-valley.jpg" alt="The valley around Willow Ford, six by four and a half kilometres: the river, a large wood to the north-east, patchy fields, the mill brook" %}

*The valley around it at 250 m squares: woods painted as canopy, fields that thin out away from town.*

## Hand it to your agent

Clone the repository, install it, and start Claude Code or Codex in the folder. Then ask for a place:

> Make a fishing village of about 200 people on the north shore of a lake, with a temple on a rise. 25 m squares for Roll20.

The agent scaffolds a world file, renders a quick draft and opens a contact sheet: the whole map with a coordinate grid, close-ups of the busiest parts, and an audit that rings houses standing in water or on a road, overlapping buildings, colliding labels and a grid that does not line up. It fixes what it finds, renders again, and finishes with a JPG and a `.uvtt` file for Roll20 or Foundry, named pins, and a note of what it invented. No browser and no network needed after installing; a draft takes about ten seconds.

## Does it work? A benchmark

I wanted to know whether a fresh agent could actually do this with nothing but the repository. So the repository carries its own benchmark: a script hands a headless agent a clean copy and one request, and nobody answers its questions. There were four requests: a lake fishing village, a walled crossroads town, a ruined river landing at 5 ft squares, and a forest hamlet with a watermill. Runs used Claude Code with Sonnet 5.5 and Codex with gpt-6.2-astra, with and without the skill.

The first round showed the same mistakes from both agents: walls drawn as circles, clearings as ellipses, a town wall with an empty belt inside, sparse battle maps. Each mistake turned into a rule or a library feature, and the reruns got better.

{% include responsive-image.html src="/assets/images/projects/settlement-atlas-bench-walled-before.jpg" alt="Walled town from the first round: a near-circular wall with an empty belt between the wall and the houses" %}

*First round: a wall a compass could draw, with nobody living along the inside of it.*

{% include responsive-image.html src="/assets/images/projects/settlement-atlas-bench-walled-after.jpg" alt="Walled town after the fix: an irregular wall that hugs a dense town, four gates, suburbs along the roads" %}

*After the fix: the wall follows the town, houses reach it, suburbs spill out of the gates.*

With the final skill, all eight runs produced a usable, correctly gridded Roll20 map in under five minutes, with a clean audit. Runs without the skill did well too: most of the quality comes from the engine and its examples, and the skill adds specific rules and the habit of looking at the result. One run per case and one judge, so the scores are a direction, not a measurement. The [gallery](https://github.com/BabyToad/settlement-atlas/blob/main/bench/RESULTS.md) has every map.

{% include responsive-image.html src="/assets/images/projects/settlement-atlas-bench-landing.jpg" alt="Battle map of a ruined river landing by Claude Code: plank floors with holes, a smashed boathouse, a broken pier and reeds" %}

*A ruined landing at 5 ft squares, by Claude Code. Battle maps get their best detail from the agent drawing its own.*

{% include responsive-image.html src="/assets/images/projects/settlement-atlas-bench-lake.jpg" alt="Lake fishing village by Codex: lanes climbing from a fish landing to a temple on a rise" %}

*A lake fishing village, by Codex.*

## Limits

Top-down exteriors only: buildings are roofs, with no interiors and no lighting walls in the Roll20 file. One art style, a warm painted atlas that suits river country; teaching the agent other looks is the next step.

## How it was made

Directed by me, built by Claude Opus 5.5 from my campaign pipeline, and tested by Claude Code and Codex agents working blind. Rendering uses resvg (MPL-2.0); the fonts are IM FELL English and Ma Shan Zheng (OFL). The code is MIT.

<p><small>This page's text was drafted by Claude and has not yet been rewritten by Jonas.</small></p>
