---
layout: project
title: Moth Road
description: "A short game set at Thousand Waterfall Temple. Six Springs makes lotus tea, shares supper with Mali and rows out onto the pond."
date: 2026-12-22
last_modified_at: 2026-12-22
status: released
featured: true
featured_order: 2
thumbnail: /assets/images/projects/moth-road-thumb.png
image: /assets/images/projects/moth-road-thumb.png
show_thumbnail: false
tags: [godot, game-dev, game-design, ai]
toc: false
game_release: moth_road
---

Moth Road follows [Six Springs Three Rivers]({{ '/projects/six-springs.html' | relative_url }}) through one day at Thousand Waterfall Temple in *Throne and Wheel*. She gathers a lotus flower for tea, meets Mali on the bridge for supper and takes a boat out after dark.

<figure class="project-footage">
  <video controls playsinline preload="none" width="960" height="720" poster="{{ '/assets/images/projects/moth-road-tea.png' | relative_url }}" aria-label="Moth Road gameplay">
    <source src="{{ site.data.moth_road.preview | media_url }}" type="video/mp4">
    <track kind="captions" label="English" srclang="en" src="{{ '/moth-road/gameplay.vtt' | relative_url }}">
    <a href="{{ site.data.moth_road.preview | media_url }}">Watch the gameplay recording</a>
  </video>
  <figcaption>Gameplay, 33 seconds. Recorded in Godot.</figcaption>
</figure>

The game uses fixed camera angles and painted backgrounds. Six Springs and Mali are 3D models. The camera looks down at Six Springs’ hands as she lights the lamps, pours tea and splits an egg. The picture is rendered at 320 × 240 pixels.

## Playing

Use a keyboard or a gamepad. Choose **Begin** for the whole day or **Scenes** to start with tea, supper or the boat. Allow about ten minutes for the whole day. There are no save files.

Walk with the arrow keys or the left stick. Press **E** or **Cross** to interact, **F** or **Square** to sip, and **Esc** or **Circle** to step back. **F1** or **Start** opens the field book.

The Windows download is a portable 64-bit build. Extract the folder and run `MothRoad.exe`.

[Game and recording credits]({{ '/moth-road/credits.txt' | relative_url }}) · [Godot and third-party notices]({{ '/moth-road/godot-notices.txt' | relative_url }})
