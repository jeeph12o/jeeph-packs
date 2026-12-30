# Jeeph Packs Train — source verification procedure

Verify every technique, reference, example, animation, model, or asset before filing it.

## Project scan

1. Start in the current project folder for each training topic. Use the named project subfolder when the workspace contains multiple projects. Check supplied attachments and search relevant filenames, reference folders, cue sheets, notes and asset lists. Try spelling variants and aliases. Skip unrelated projects, backups, caches and dependencies.
2. Inspect likely matches locally. Give each candidate's project-relative path and one distinguishing detail, such as a timestamp, move or cue name. A saved URL identifies a lead; it does not establish that the media is on disk. Never open remote links or run online searches during this step.
3. **Match found:** use the [local reference question](training-rounds.md#start-here) and wait, unless the user already gave that exact choice. For local only, use the selected project material and skip all online research, including `last30days`. If evidence is incomplete, ask for the missing source or file. For additional references, keep the local match for comparison and follow the appropriate online route below.
4. **No match:** use any supplied reference first, then look online for missing evidence unless the user requested offline work. If the folder was inaccessible, report that and ask for its path or permission to browse. A failed scan does not establish that the project has no references.

Keep project files local. Use only public search terms. Browsing permission does not authorize uploads, cloud analysis, sound selection or pack edits.

## Online references

For general reference searches, use `browser` in this order. For all sound effects go directly to [Myinstants confirmation](#myinstants-confirmation).

1. **TikTok first.** Search the topic, creator, aliases and relevant hashtags. Compare relevant posts by visible views, then likes, shares or comments when available. Inspect the most viral relevant examples you can verify. Record the post URL, creator, visible counts and date checked. If counts are hidden or access fails, say so and avoid claiming a ranking.
2. **Fandom next.** Look up the relevant Fandom wiki page. Compare names, moves, costumes, locations and credits. Follow citations to primary sources. Note when no relevant page is available.
3. **Broaden as needed.** Use `last30days` for recent examples and search other sites for corroboration or gaps. Prefer the original creator, studio or publisher for attribution. Popularity helps pick examples; authorship needs evidence. If a site is unavailable, report the gap and continue in order.

## Myinstants confirmation

Reuse approved project recordings. For each missing effect, search Myinstants before proposing generation. This applies to everyday effects like footsteps and impacts as well as “Huss Huss Huss”, “wala kaming pakialam”, “ma ano ulam”, Vine Boom, “fahh” and fart sounds. Check for a standalone effect when results also include music edits.

1. Reuse the exact Myinstants link supplied by the user or found in project notes. If an online search is needed and allowed, search [Myinstants US](https://www.myinstants.com/en/index/us/) by name and spelling variants. Open the best candidate's individual button page and check its title and URL. In local-only mode, present an existing link as unverified without opening it, or present the selected local recording by path.
2. Ask the [soundboard question](training-rounds.md#sound-effects-and-sync) with the title and full individual button URL (`https://www.myinstants.com/en/instant/<slug>/`). A homepage, search page or raw MP3 URL cannot replace the button link. For a file with no button, identify the exact file. Wait before downloading, extracting, timing, mixing, applying or filing the sound. A request to browse or a matching title does not confirm the sound.
3. **If the user says yes**, use only that confirmed choice for this cue. Reuse an explicit confirmation for the same selection. [Save the approved effect in the project](#save-myinstants-effects-in-the-project). For timing or WAVs follow [Recorded sound effects](#recorded-sound-effects).
4. **If the user rejects the button or no match works**, discard the candidate and [offer a link, file or one generation attempt](training-rounds.md#generation-approval). If offline or the search failed, explain that the results could not be checked. Respect local-only choices. Confirm any replacement link or file before use. A dismissal leaves the cue pending.

## Save Myinstants effects in the project

1. For notes or links only, record the approved source and stop. Otherwise, check that the intended use is authorized. Keep approved effects in the project's existing sound folder or `<project>/audio/sfx/myinstants/`. Keep recordings out of installed skills.
2. Check the project cue sheet and existing files for the same button. Reuse a valid local original. If missing and online access is allowed, download the original sound effect from the approved button's own audio link. Use the button slug with its ID and the original extension, such as `huss-huss-huss-prime-quality-4789.mp3`. Preserve existing files and keep edits separate.
3. Verify that the entire file decodes and has a positive duration. Record its project-relative path, duration, cue if known and exact button URL in the project cue sheet. Check the spoken onset separately when syncing.
4. If offline, the download fails or the file cannot be verified, mark it pending and request a local audio copy. Never replace a confirmed selection with a different button.

## Video

Use `watch` to inspect distinctive frames at relevant timestamps. Captions alone cannot establish a visual match.

Local video (`SKILL_DIR` points to the installed `watch` folder):
```
python "$SKILL_DIR/scripts/watch.py" "<local-path>" --question "<question verbatim>" --engine local --no-whisper
```

Do not switch engines without asking. If a Gemini run fails, report the failure and offer to rerun with `--engine local`.

Record timestamps, distinguishing details, and the match.

## Recorded sound effects

1. For notes only, use supplied evidence and skip extraction. Label picture-only contact times as visual estimates. Keep measured sound onsets separate from picture contacts.
2. For measured cues or WAV cuts, reuse `@jeeph-sfx-extractor` or call the `skill` tool with `{"id":"jeeph-sfx-extractor"}` if available. If the skill or a dependency is missing, name it, state which measurements are unavailable and offer notes from existing evidence. Continue other approved training.
3. Work offline with the verified project copy of the approved Myinstants effect, a user-supplied recording or a file selected from an authorized local library. If the recording is still missing or silent, ask for a local copy with audio. Keep the original intact. Use a fresh output folder in the user's project, outside all skills.
4. Follow the extractor's workflow. Inspect audio tracks, limit the scan to the requested `--start` and `--end`, and preserve source timestamps. For picture sync, pass the target `--fps` and compare each cue with the contact frames. For audio alone, use recording time. Review detected candidates before naming them. Compare any filtered cuts with the raw audio and flag overlap or lost tails.
5. Report the source, cue times, sync basis, checks performed and whether anyone listened. For requested exports, link the WAVs, `cues.csv` and `index.html`. Keep recordings and generated files in the project. Propose only reusable timing and editing notes for production. Follow the trainer's confirmation rule before filing.

## Text or images

Extract specific terms, credits or descriptions. Compare emblems, costumes, move names or interface text with the selected local material. When the [project scan](#project-scan) permits browsing, use those clues in [Online references](#online-references) and compare the visuals with published images or footage.

## Record

Record the match, local path or supporting URL, distinguishing details and timestamps for video. Distinguish a confirmed button from an auditioned or measured recording. State uncertainty when evidence is incomplete. Do not assign a folder until the source is clear.

## Platform vs inspiration

Treat platform and inspiration as separate facts. Roblox recreation inspired by Jujutsu Kaisen → record `roblox` and `jujutsu-kaisen` separately. If it may be Roblox and unconfirmed, ask the user directly before filing.
