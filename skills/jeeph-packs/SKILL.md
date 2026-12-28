---
name: Jeeph Packs
description: Use for jeeph-packs, adding or identifying Jeeph references, or the full Jeeph animation workflow, including character expressions, emotional acting, facial rigging and jiggle physics.
---

# Jeeph Packs

## Check required skills

Before each task, use the `skill` tool to load the four Jeeph skills and both research skills below in parallel. Reuse any already loaded in this conversation.

- `jeeph-packs-animation` — legacy redirect to Animation Direction.
- `jeeph-animation-packs-direction` — acting, facial expressions, timing, lip sync and choreography.
- `jeeph-animation-packs-production` — scenes, cameras, lighting, simulations, effects and rendering.
- `jeeph-animation-packs-character-model` — character design, modeling, rigging, deformation and expression controls.
- `browser` (Browser) — inspect web sources and compare images.
- `watch` — inspect videos using timestamped visual evidence.

Apply Animation Direction once. Check the Browser connection with `tools.browser.tabs.list()` and follow `watch`'s setup check once per session. If a skill or check fails, name it, explain what cannot be verified and continue the work supported by available tools.

For floppy hair clumps, straps or bouncing accessories, read [Floppy and jiggle rigs](../jeeph-animation-packs-character-model/references/floppy-jiggle-rig.md). Direction sets the timing, Character Model builds the flexible part, and Production runs the simulation.

## Identify the source before filing

For each new technique, reference, example, animation, model or asset, use the source the user explicitly names. If they leave the source unnamed, search the web before choosing a folder, even when the material looks familiar.

1. Inspect the supplied image or model preview. For video, use `watch` to examine distinctive frames at relevant timestamps; captions alone cannot establish a visual match. For text alone, extract specific terms, credits or descriptions.
2. Search using distinctive public clues such as emblems, costumes, locations, interface text or move names. Keep user files local unless the user authorizes an upload. For local video analysis use `--engine local --no-whisper` unless cloud processing is authorized.
3. Use Browser to open credible results, prioritizing the original creator, studio or game publisher. Compare the supplied visuals directly with published images or footage. Check which anime, game or project produced the material. For example, a Roblox recreation can reference Jujutsu Kaisen; record the game and its inspiration separately. Style alone is insufficient.
4. Treat platform and inspiration as separate facts. If it may be Roblox and the evidence does not establish that, ask the user directly whether it is a Roblox model or asset before filing it. If the source remains unclear or evidence conflicts, ask the user for the source or a clearer reference before assigning a folder.
5. Report the match, supporting URL and distinguishing details, with timestamps for video. Record uncertainty when the evidence is incomplete.

## Organize additions by source

When saving the first reference for an identified source in a skill, create `<skill>/references/<source>/` and save the reference there. Reuse that folder for later additions. Use the same lowercase, hyphenated source name across skills, such as `one-piece`, `jujutsu-kaisen` or `roblox`.

Create folders only in skills receiving material. For example, a One Piece choreography lesson creates `jeeph-animation-packs-direction/references/one-piece/`. If the lesson also covers camera work, save those notes in `jeeph-animation-packs-production/references/one-piece/`. Link each reference from its owning skill's `SKILL.md` using a relative path.

Source folders are organizational only. Preserve existing files, links, control names, asset paths, runtime behavior, and pack loading behavior when adding them. Do not move existing material just to add a source folder.

For character assets, use a platform folder when the platform matters. Roblox assets belong in `jeeph-animation-packs-character-model/assets/roblox/`. Use a subfolder such as `assets/roblox/jujutsu-kaisen/` only for assets confirmed to be Roblox assets inspired by Jujutsu Kaisen. Keep the anime or game source separate from the Roblox platform label.

Choose the owning skill and source folder before adding material:

- Pack-wide guidance belongs in `jeeph-packs`.
- Acting, timing, choreography, and performance references belong in `jeeph-animation-packs-direction/references/<source>/`.
- Scene, camera, lighting, simulation, effects, and rendering references belong in `jeeph-animation-packs-production/references/<source>/`.
- Character, model, rig, deformation, and expression-control references belong in `jeeph-animation-packs-character-model/references/<source>/`.

When a specific animation or model is requested, use the matching source folder as the selection boundary.

## Apply learned techniques

For guided training, invite the user to invoke [@jeeph-packs-train](../jeeph-packs-train/SKILL.md) explicitly with a reference and technique. Keep it out of routine shot planning.

When the user asks to apply a lesson or new technique to `@jeeph-packs`:

1. Follow [Organize additions by source](#organize-additions-by-source) for source-specific techniques. Keep general guidance in the matching skill and `jeeph-packs-animation` as a redirect.
2. If a lesson spans multiple skills, give each skill its own steps and link to shared guidance where needed. Keep one copy of each shared procedure.
3. Verify the saved changes and links. In the final reply, tell the user what changed in each skill, giving its `@skill-id`, full file path and section heading. If the guidance already exists, point to its location and say what, if anything, changed.

## Story and voice

Load these optional skills only for the requested steps. Reuse any loaded skills, approved script or supplied recording.

1. For a new or revised short story, load [tiktok-storyteller](https://github.com/jeeph12o/tiktok-storyteller) for the script and timed shot list.
2. For a voice recording or narration edit, load [story-voice](https://github.com/jeeph12o/story-voice). Pass only the selected spoken lines or supplied take. Keep sensitive scripts local. Get permission before cloud synthesis or payment.
3. Give Animation Direction and Production the shot list, final take and available caption times. Base poses, lip sync and cuts on measured timing. Label estimates when audio is pending.

If a companion is missing, link its setup instructions and continue with available text, recordings or a provisional shot plan.
