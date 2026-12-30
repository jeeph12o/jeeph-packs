---
name: Jeeph Packs Train
description: Train Jeeph Packs only when the user requests training directly or accepts the offer to learn missing techniques before reanimation. Render visual exercises in Blender 3D with Helium Sunlight or the requested reference style.
---

# Jeeph Packs Train

Train @jeeph-packs from project references first. Ask before expanding a local match to a web search. Verify the selected source, then file each approved technique in the skill that owns it.

## Blender 3D training renders

Render visual exercises, reconstructions, previews and resumed reanimations in Blender 3D. Follow the [Blender 3D render contract](../jeeph-packs/references/blender-3d-render-contract.md). Match the requested reference or existing project; default to [Helium Sunlight](../jeeph-packs/references/blender-3d-render-contract.md#helium) for new exercises. Use 2D motion studies and extracted poses as reference inputs. Keep notes-only work and source inspection separate from rendering. Preserve the approval and upload rules below.

## Training during reanimation

For a reanimation request, start training only after the user accepts the [training offer](../jeeph-packs/SKILL.md#check-for-missing-techniques-before-reanimation) or explicitly asks to train first.

- Use the approved gaps as the lesson and retain the existing clip as the reference. Keep the original deliverable and constraints. Reuse inspected frames, timestamps and answers. Run the project scan for each new gap even if intake is complete.
- Consent to train covers the agreed techniques only. Wait for explicit approval before applying lessons to installed skills, unless the user explicitly requested automatic application. Obtain separate permission for uploads or cloud processing.
- After verifying approved changes, resume the original reanimation with the new guidance. If the user declines saving, leave the pack unchanged and continue with existing guidance. Flag any remaining approximations by timestamp. Skip the training offer for gaps already handled.

## Learning from social posts

When the user asks to study their own TikTok or YouTube posts or performance reports, reuse or load the optional `jeeph-packs-social` companion if installed. Follow its first-use rule once. If absent, continue with supplied evidence. Skip account prompts for ordinary training. Keep account data and private reports out of saved lessons. Confirm each proposed lesson before editing.

## Before each session

Reuse skills already loaded in this conversation. Load the relevant skills in parallel. Defer online research tools until the project scan permits browsing and reconstruction tools until the user chooses reconstruction.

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

Before first use in a session, check the browser connection with `tools.browser.tabs.list()` for online research and follow `watch`'s setup check for video inspection. Skip online checks for local-only work. If a skill or check fails, name it, state what cannot be verified, and continue with the available tools.

## How a training session works

A session has four phases, each with its own questions:

1. Identify what to learn and scan the project folder.
2. Verify the chosen references and confirm any soundboard selections.
3. Organize by source into jeeph-packs skill folders
4. Apply the lesson to @jeeph-packs

### Phase 1: Identify what to learn

Once the topic is clear, follow [Project scan](references/source-verification.md#project-scan) before any online lookup. If a match exists, show the path and ask whether to use it alone or also browse for more. Reuse an explicit choice or wait for the answer. Carry that choice into Phase 2.

Use `grill-me` for decision ordering: ask only questions whose prerequisites are settled. Use the [question guide](references/training-rounds.md) to pick the next relevant question. In this workflow, present one question at a time, even when several decisions are ready.

### Ask interactively in every phase

1. Use OpenCode's `question` tool with exactly one item in `questions` per call. Set `multiple: false` unless the answers can be combined. Give the question a short header and put the recommended option first with `(Recommended)` in its label when there is a defensible default.
2. Offer choices relevant to the task. For a URL, path, timestamp, or other free-form detail, say what to enter under the tool's built-in **Type your own answer** option. Do not add a duplicate option. If an answer requires an attachment, let the user attach it in chat and wait for the file.
3. Wait for the answer before choosing the next question. Reuse answers already given, verify facts you can check, and skip branches that do not apply. If the user dismisses the prompt, wait for their reply before making that decision. If the host lacks the tool, ask the same single question in chat and wait.
4. Apply this rule to intake, follow-ups, unresolved source or platform questions, and the final confirmation. Summarize the proposed lesson, evidence, and destination in the confirmation prompt. Wait for approval before writing to the pack unless the user explicitly requested automatic application; if the user requests a change, ask the next relevant question.

### Phase 2: Verify the source

Use the project scan result. For online research, follow [TikTok, Fandom and primary sources](references/source-verification.md#online-references). Keep local-only work offline.

For each missing effect, [check Myinstants first](references/source-verification.md#myinstants-confirmation) when browsing is allowed. Confirm the exact selection even for notes or automatic filing. [Save approved recordings in the project](references/source-verification.md#save-myinstants-effects-in-the-project) and reuse the originals. If no match works, offer a link, file or generation. [Ask before every generation attempt](references/training-rounds.md#generation-approval), including retries and variations. For measured cues or WAVs, follow [Recorded sound effects](references/source-verification.md#recorded-sound-effects). Skip extraction for notes only.

Follow [source verification](references/source-verification.md). Keep private details out of searches. Ask before uploading files, using cloud processing or spending credits. For notes only, skip reconstruction. For selected reconstruction, use `motion2code` for flat 2D animation or `scenario-video-to-motion` for human motion on a skeleton. Use authorized material and compare results with the reference at the recorded timestamps. If tools are missing, offer notes instead.

For [video](references/source-verification.md#video), inspect timestamped frames with `watch`. For [text or images](references/source-verification.md#text-or-images), compare distinctive details against the selected references.

Record the match, local path or supporting URL, distinguishing details and relevant timestamps. Keep [platform and inspiration](references/source-verification.md#platform-vs-inspiration) separate. If the source is unclear or evidence conflicts, ask the user for the source or a clearer reference before filing.

### Phase 3: Organize by source

When saving the first reference for an identified source, create `<skill>/references/<source>/` using the lowercase hyphenated source name (e.g., `one-piece`, `jujutsu-kaisen`, `roblox`). Reuse that folder for later additions.

- Performance references → `jeeph-animation-packs-direction/references/<source>/`
- Scene, camera, lighting, simulation, visual effects, sound effects, audio sync and rendering → `jeeph-animation-packs-production/references/<source>/`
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
- `jeeph-sfx-extractor` (optional, installed separately) — measure sound cues and cut local recordings for [sound effects lessons](references/source-verification.md#recorded-sound-effects)
- `motion2code` — reconstruct video animation as SVG/GSAP code (flat shapes, one GSAP timeline, verified frame by frame against the source)
- `scenario-video-to-motion` — extract 3D human motion from video onto a skeleton (upload clip, fit, recommend member, dry_run, run, inspect, download)
- `caveman` — terse output voice for this skill

## Output contract

Caveman voice: answer first, kill ceremony, short words, one idea per sentence, no em/en dashes outside quotes, no ## headers in body, no greeting or closer. Preserve all technical terms, paths, and errors verbatim.

When a source is confirmed, report the match, local path or URL, distinguishing details, applicable timestamps and target folder. For Myinstants include the approved button URL and the saved project path or state why the file is pending. When uncertain, state uncertainty and do not assign a folder.

For training during reanimation, include the training report with the original deliverable. Include the `.blend`, rendered files and lighting checks for visual exercises. For standalone training, stop after the report and any agreed exercise.
