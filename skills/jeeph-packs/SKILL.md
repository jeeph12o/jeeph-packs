---
name: Jeeph Packs
description: Coordinate Blender 3D animation with the 12 principles of animation. Use for full shots, reanimating clips, character acting and rigs, jiggle physics, camera angles, effects, sound sync, story renders or organizing Jeeph references.
---

# Jeeph Packs

## Ask before making an animation

For each new animation, reanimation or animated preview, including a story handoff, settle the creative brief **before designing the shot, blocking or rendering**. The first skill handling the animation asks. Reuse the user's instructions and approved project choices. Treat a reference as binding only for the aspects the user wants matched. A motion reference alone leaves art style and lighting open.

Use `question` in the user's language. Ask the missing choices together in one call, with `multiple: false` for each. Tailor the examples to the scene, allow custom answers and offer **You choose** for each choice. Offer **Match reference** or **Keep project settings** when applicable.

| Header | Question | Example choices |
|---|---|---|
| Animation style | How should the movement feel? | Natural and fluid, snappy and exaggerated, stepped poses, stop-motion |
| Art style | What should the characters and world look like? | Realistic 3D, cel-shaded anime, clay, graphic low-poly |
| Lighting | How should the scene be lit? | Soft daylight, warm sunset, dramatic shadows, neon night |

Include other open choices that affect the result: mood and color palette, setting, camera movement and framing, duration and aspect ratio, or sound. Keep the questions short. For training exercises, follow the trainer's one-question-at-a-time rule.

**Wait for answers.** If `question` is unavailable, ask in chat. Dismissal or silence leaves the animation paused. Honor “you choose” for the delegated choices and “skip questions” for the remaining brief. When the brief is complete, summarize it once and proceed without a second approval. Pass it to Direction, Character Model and Production, including both reanimation paths. Reuse it across shots, revisions and resumed work unless the user changes direction.

Skip this questionnaire for advice, reviews, planning alone, standalone assets, stills, audio-only work, unchanged rerenders and skill maintenance.

## Animation core

For every animation, model, shot plan or review, apply [the 12 principles of animation](references/animation-core.md) before making creative choices. Read the shared guide once and give Direction, Character Model and Production the same intent, constraints and cue times.

Use the requested design and source for character identity and asset selection. Apply the core to how the character moves, how the shot is framed and how the action sounds. Keep ordinary production independent of training and optional add-ons.

## Creative direction

Animation Direction leads acting, poses and timing. Use the [optional Alan Becker study](../jeeph-animation-packs-direction/references/alan-becker/study.md) only when requested or when the brief names Alan Becker or Studio 3D as a creative reference. A rig choice alone does not select a style.

## Blender 3D delivery

Render animations, reanimations, previews and finished stories in Blender 3D. Preserve the user's style, existing art direction and reference matches. Pass the chosen look and timings to Production through both reanimation branches and Story Writer handoffs. Follow the [Blender 3D render contract](references/blender-3d-render-contract.md) for the editable `.blend` and verified render. Keep advice, notes, planning, sound and maintenance within their stated scope.

## Blender Director integration

For Blender asset work, technical planning, scene reviews and shot production, automatically load or reuse `blender-director` from [arjun988/blender-skills](https://github.com/arjun988/blender-skills) when installed before choosing specialists or operating Blender. Invoking Jeeph Packs alone is sufficient. Resolve skills from the current catalog and read their `SKILL.md` files at the listed paths. Resolve Director's references relative to its own folder. Skip this handoff for purely creative advice, audio-only work, reference filing, skill maintenance and connection-only checks.

- **Jeeph Packs leads creative direction.** Animation Direction sets acting, choreography, poses, contacts and timing. Character Model defines appearance, rig requirements and controls. Production defines staging, camera intent, lighting, effects, audio cues and delivery. Carry the user's references, style, cue times and constraints into one shared brief. Review the result against those choices.
- **Blender Director leads technical execution.** Use its full Skill Routing table and, for complex tasks, its `references/skill-routing.md`. Select and read the relevant primary and supporting skills for each phase, including style and validation where applicable. List the selected skills and roles in the same brief before production. Reuse loaded skills and add specialists as needs change. For example, a character walk may need `rigging` and `animation`, while a lighting correction may only need `lighting` and `lookdev`.
- **Run one workflow.** Director sequences the technical passes, executes through the MCP workflow below and validates the result. Keep the requested scope, creative choices and Jeeph render contract intact. Use game budgets and engine exports only for relevant deliverables. Resolve technical problems within the brief and flag any tradeoff that requires changing the user's intent.

If Director or a selected specialist is unavailable, name the missing skill, continue supported work with the available Jeeph skills and MCP tools, and report any unverified steps.

## Blender MCP workflow

Use the configured [Blender MCP server](https://github.com/ahujasid/blender-mcp) by default whenever Jeeph Packs needs to inspect, build, animate, preview or render a Blender scene. Share one connection and one set of scene checks across Director and the selected specialists. Skip MCP for advice, planning from supplied material, audio-only work and skill maintenance unless the request needs live scene data.

1. **Check the connection.** Inspect the available Blender tools. Use the tool names and parameters exposed by the connected version. Call `get_addon_status` once at the start of live work, then `get_scene_info` with settings. Confirm the target file, scene, camera, frame range and relevant objects before editing. For a connection test, report the result and stop here.
2. **Work in passes.** Use the available MCP tools directly, including `execute_blender_code` for focused Blender Python changes. Keep reviews read-only. Protect existing work with a separate copy before destructive edits. Recheck affected objects and settings after each major pass. If a call times out, inspect the scene before retrying to avoid duplicating edits.
3. **Inspect the shot.** Use `look(mode="frames", view="camera", frames=[...])` at key poses, contacts, cuts and the first and last frames. Check timing, silhouettes, foot sliding, clipping and framing. Use `look(mode="camera", shading="rendered")` for material and lighting proofs. Correct issues within scope and recheck the affected frames.
4. **Verify delivery.** For requested renders, follow the Blender 3D render contract above. Reopen the saved copy in a separate Blender process, then inspect the actual output for dimensions, frame count, timing and requested audio sync. Distinguish previews from final renders. Use local rendering by default. Obtain explicit approval before paid or cloud operations.

If MCP is unavailable, report the specific failure. Use local Blender in background mode for file-based work when the correct input is available and the task allows it. If the task depends on an unsaved live scene, preserve it and explain what needs reconnecting. State which checks remain unverified.

## Load the Jeeph skills

Before each task, use the `skill` tool to load the four Jeeph skills below in parallel. Reuse any already loaded in this conversation. Apply Animation Direction once.

- `jeeph-packs-animation` — legacy redirect to Animation Direction.
- `jeeph-animation-packs-direction` — acting, facial expressions, timing, lip sync and choreography.
- `jeeph-animation-packs-production` — scenes, cameras, lighting, simulations, visual effects, sound effects, sync, mixing and rendering.
- `jeeph-animation-packs-character-model` — character design, modeling, rigging, deformation and expression controls.

## Use external tools on demand

For planning, timing or advice from a supplied brief, skip external setup checks. Load each research skill only when its task arises:

- For web research or online image comparison, load `browser` and check `tools.browser.tabs.list()` before first use in the session.
- For video inspection, load `watch` and run its setup check before first use in the session. Use `--engine local --no-whisper` unless the user authorizes cloud processing.

If a needed skill, application or check is unavailable, name it, explain what remains unverified and continue supported work. Offer setup guidance or request evidence such as timestamped frames. Leave uncertain sources unfiled until the user confirms them or the evidence resolves the match.

For floppy hair clumps, straps or bouncing accessories, read [Floppy and jiggle rigs](../jeeph-animation-packs-character-model/references/floppy-jiggle-rig.md). Direction sets the timing, Character Model builds the flexible part, and Production runs the simulation.

## Check for missing techniques before reanimation

Run this check when the user asks to reanimate a video clip. Skip it when the trainer loads this pack for guidance or returns to the same request.

1. Before blocking, inspect the requested shots with `watch`. For local clips use `--engine local --no-whisper` unless the user authorized cloud processing. Note the timestamps for required action, timing, camera moves, effects, lighting, simulations and rig behavior. If the clip is missing or a key moment is unclear, ask for the clip or a clearer view before judging coverage.
2. Check each technique against the owning skill's general guides and relevant source references. A new clip or missing source folder alone does not mean a technique is missing. If existing guidance covers the requested result, proceed without a training prompt.
3. Group uncovered techniques into one short list with timestamps. Use `question` with one item and `multiple: false`: “The pack lacks guidance for [techniques and times]. Should I learn these with @jeeph-packs-train before reanimating?” Offer **Learn first (Recommended)** and **Continue with limits**. If the tool is unavailable, ask in chat. Wait for an explicit choice. If dismissed, wait for a reply.
4. **Learn first:** Pause reanimation. Call the `skill` tool with `{"id":"jeeph-packs-train"}` and start training in this conversation. Reuse the trainer if already loaded. Pass the original request, clip, inspected frames, timestamps, approved gaps and known constraints. Follow the [reanimation handoff](../jeeph-packs-train/SKILL.md#training-during-reanimation). If loading fails, report the failure and leave the request paused.
5. **Continue with limits:** Skip training and pack edits. Reanimate with existing guidance. Identify approximations or omissions by timestamp. Do not repeat the offer for those gaps on this request.

## Identify the source before filing

During `@jeeph-packs-train`, follow the trainer's [project scan and source choices](../jeeph-packs-train/references/source-verification.md#project-scan) in place of the search steps below. Respect local-only choices and confirm each soundboard button before use.

Outside training, use the source the user explicitly names for each new technique, reference, example, animation, model or asset. If they leave the source unnamed, search the web before choosing a folder when online research is allowed. For offline work, ask for missing evidence.

1. Inspect the supplied image or model preview. For video, use `watch` to examine distinctive frames at relevant timestamps; captions alone cannot establish a visual match. For text alone, extract specific terms, credits or descriptions.
2. Search using distinctive public clues such as emblems, costumes, locations, interface text or move names. Keep user files local unless the user authorizes an upload.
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
- Scene, camera, lighting, simulation, visual effects, sound effects, sync, mixing and rendering references belong in `jeeph-animation-packs-production/references/<source>/`.
- Character, model, rig, deformation, and expression-control references belong in `jeeph-animation-packs-character-model/references/<source>/`.

When a specific animation or model is requested, use the matching source folder as the selection boundary.

## Apply learned techniques

For guided training, invite the user to invoke [@jeeph-packs-train](../jeeph-packs-train/SKILL.md) explicitly with a reference and technique. Keep it out of routine shot planning.

When the user asks to apply a lesson or new technique to `@jeeph-packs`:

1. Before editing installed skills, save dated copies of every affected file outside the skill folders. Keep the backup until the user confirms the changes are uploaded to GitHub. If Git is available, preserve a commit or branch too. Report the backup path.
2. Treat training results as proposals. Wait for the user's explicit approval before applying them to installed skills, unless the user explicitly requested automatic application.
3. Follow [Organize additions by source](#organize-additions-by-source) for source-specific techniques. Keep general guidance in the matching skill and `jeeph-packs-animation` as a redirect.
4. If a lesson spans multiple skills, give each skill its own steps and link to shared guidance where needed. Keep one copy of each shared procedure.
5. Verify the saved changes and links. In the final reply, tell the user what changed in each skill, giving its `@skill-id`, full file path and section heading. If the guidance already exists, point to its location and say what, if anything, changed.

## Optional sound-effects add-on

When the user asks to extract or retime sound effects from supplied local media, load `jeeph-sfx-extractor` if installed. Keep this add-on optional and media offline. If it is missing, link the [separate Jeeph SFX Extractor release](https://github.com/jeeph12o/jeeph-sfx-extractor/releases/tag/v1.0.0). Do not invoke it for ordinary animation or audio-planning tasks.

## Social accounts and posts

For TikTok or YouTube profile links, studying the user's posts, preparing uploads or reviewing analytics, load the optional `jeeph-packs-social` companion once if installed. If absent, skip account prompts and work from supplied clips or reports. For bookmark requests, explain how to install the separate companion. Keep ordinary shot planning, script writing and narration free of account prompts.

## Story and voice

Load these optional skills only for the requested steps. Reuse any loaded skills, approved script or supplied recording.

1. For a script and timed shot list, load `story-writer` if installed. For short videos, [TikTok Storyteller](https://github.com/jeeph12o/tiktok-storyteller) is also supported. Wait for the user's story choice before planning a new animation.
2. For a voice recording or narration edit, load [story-voice](https://github.com/jeeph12o/story-voice). Pass only the selected spoken lines or supplied take. Keep sensitive scripts local. Get permission before cloud synthesis or payment.
3. Give Animation Direction and Production the shot list, final take and available caption times. Base poses, lip sync and cuts on measured timing. Label estimates when audio is pending.

If a companion is missing, link its setup instructions and continue with available text, recordings or a provisional shot plan.
