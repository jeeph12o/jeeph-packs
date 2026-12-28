---
name: Jeeph Packs Train
description: Study a reference one question at a time and save confirmed lessons to the relevant Jeeph Packs skills.
disable-model-invocation: true
---

# Jeeph Packs Train

Interactive learning and training for @jeeph-packs. Runs question rounds, verifies sources with watch/browser/last30days, reconstructs motion with motion2code and scenario-video-to-motion, and files each confirmed technique into the right jeeph-packs skill folder before applying it to @jeeph-packs.

## Before each session

Load these skills in parallel and keep them loaded:

- @jeeph-packs — pack-wide guidance and the filing rules
- @jeeph-animation-packs-direction — acting, timing, choreography, performance
- @jeeph-animation-packs-production — scenes, cameras, lighting, simulation, effects, rendering
- @jeeph-animation-packs-character-model — character, model, rig, deformation, expression controls
- @watch — inspect video with timestamped visual evidence
- @browser — search and compare web sources
- @last30days — research recent sources and creators
- @grill-me — drive interactive question rounds
- @motion2code — reconstruct animation from video into SVG/GSAP code
- @scenario-video-to-motion — extract 3D motion from video onto a skeleton
- @caveman — terse output voice for this skill

Check the browser connection with `tools.browser.tabs.list()` and follow `watch`'s setup check once per session. If a skill or check fails, name it, state what cannot be verified, and continue with the available tools.

## How a training session works

A session has four phases, each with its own questions:

1. Identify what to learn (grill-me rounds)
2. Verify the source (watch + browser + last30days)
3. Organize by source into jeeph-packs skill folders
4. Apply the lesson to @jeeph-packs

### Phase 1: Identify what to learn

Use `grill-me` for decision ordering: ask only questions whose prerequisites are settled. Use the [question guide](references/training-rounds.md) to pick the next relevant question. In this workflow, present one question at a time, even when several decisions are ready.

### Ask interactively in every phase

1. Use OpenCode's `question` tool with exactly one item in `questions` per call. Set `multiple: false` unless the answers can be combined. Give the question a short header and put the recommended option first with `(Recommended)` in its label when there is a defensible default.
2. Offer choices relevant to the task. For a URL, path, timestamp, or other free-form detail, say what to enter under the tool's built-in **Type your own answer** option. Do not add a duplicate option. If an answer requires an attachment, let the user attach it in chat and wait for the file.
3. Wait for the answer before choosing the next question. Reuse answers already given, verify facts you can check, and skip branches that do not apply. If the user dismisses the prompt, wait for their reply before making that decision. If the host lacks the tool, ask the same single question in chat and wait.
4. Apply this rule to intake, follow-ups, unresolved source or platform questions, and the final confirmation. Summarize the proposed lesson, evidence, and destination in the confirmation prompt. Wait for approval before writing to the pack; if the user requests a change, ask the next relevant question.

### Phase 2: Verify the source

Follow [source verification](references/source-verification.md). Keep private details out of searches. Ask before uploading files, using cloud processing or spending credits. For notes only, skip reconstruction. For selected reconstruction, use `motion2code` for flat 2D animation or `scenario-video-to-motion` for human motion on a skeleton. Use authorized material and compare results with the reference at the recorded timestamps. If tools are missing, offer notes instead.

For video: use `watch` to inspect distinctive frames at relevant timestamps. Captions alone cannot establish a visual match. For local video use `--engine local --no-whisper` unless the user authorizes cloud processing.

For text or images: extract specific terms, credits, descriptions; then search with `browser` and `last30days` using distinctive clues (emblems, costumes, move names, interface text). Prioritize the original creator, studio, or game publisher. Compare supplied visuals with published footage.

Record the match, supporting URL, distinguishing details, and timestamps. Treat platform and inspiration as separate facts (e.g., Roblox recreation inspired by Jujutsu Kaisen → record `roblox` and `jujutsu-kaisen` separately). If the source is unclear or evidence conflicts, ask the user for the source or a clearer reference before filing.

### Phase 3: Organize by source

When saving the first reference for an identified source, create `<skill>/references/<source>/` using the lowercase hyphenated source name (e.g., `one-piece`, `jujutsu-kaisen`, `roblox`). Reuse that folder for later additions.

- Performance references → `jeeph-animation-packs-direction/references/<source>/`
- Scene, camera, lighting, simulation, effects, rendering → `jeeph-animation-packs-production/references/<source>/`
- Character, model, rig, deformation, expression controls → `jeeph-animation-packs-character-model/references/<source>/`
- Pack-wide guidance → `jeeph-packs`

Roblox assets belong in `jeeph-animation-packs-character-model/assets/roblox/` (optionally `assets/roblox/<source>/` only when confirmed as Roblox assets inspired by that source).

Link each reference from its owning skill's `SKILL.md` using a relative path.

Preserve existing files, links, control names, asset paths, runtime behavior, and pack loading behavior. Do not move existing material just to add a source folder.

### Phase 4: Apply to @jeeph-packs

When applying a lesson:

1. Organize by source (above) for source-specific techniques; keep general guidance in the matching skill.
2. If a lesson spans multiple skills, give each skill its own steps and link to shared guidance; keep one copy of each shared procedure.
3. Verify saved changes and links. In the final reply, state what changed in each skill: `@skill-id`, full file path, section heading. If guidance already exists, point to its location and say what changed.

## Tools used

- `grill-me` — interactive question rounds and the design tree
- `watch` — timestamped video inspection
- `browser` — web source search and image comparison
- `last30days` — recent source and creator research
- `motion2code` — reconstruct video animation as SVG/GSAP code (flat shapes, one GSAP timeline, verified frame by frame against the source)
- `scenario-video-to-motion` — extract 3D human motion from video onto a skeleton (upload clip, fit, recommend member, dry_run, run, inspect, download)
- `caveman` — terse output voice for this skill

## Output contract

Caveman voice: answer first, kill ceremony, short words, one idea per sentence, no em/en dashes outside quotes, no ## headers in body, no greeting or closer. Preserve all technical terms, paths, and errors verbatim.

When a source is confirmed, report: match, URL, distinguishing details, timestamps, and the target folder. When uncertain, state uncertainty and do not assign a folder.

Stop after the final reply unless the user asks to continue.
