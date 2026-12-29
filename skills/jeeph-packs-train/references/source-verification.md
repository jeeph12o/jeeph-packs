# Jeeph Packs Train — source verification procedure

Verify every technique, reference, example, animation, model, or asset before filing it.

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
3. Work offline with a user-supplied recording or a file selected from an authorized local library. For a link alone, missing file or silent video, ask for a local copy with audio. Keep the original intact. Use a fresh output folder in the user's project, outside all skills.
4. Follow the extractor's workflow. Inspect audio tracks, limit the scan to the requested `--start` and `--end`, and preserve source timestamps. For picture sync, pass the target `--fps` and compare each cue with the contact frames. For audio alone, use recording time. Review detected candidates before naming them. Compare any filtered cuts with the raw audio and flag overlap or lost tails.
5. Report the source, cue times, sync basis, checks performed and whether anyone listened. For requested exports, link the WAVs, `cues.csv` and `index.html`. Keep recordings and generated files in the project. Propose only reusable timing and editing notes for production. Follow the trainer's confirmation rule before filing.

## Text or images

Extract specific terms, credits, or descriptions. Search with `browser` and `last30days` using distinctive clues (emblems, costumes, move names, interface text). Prioritize the original creator, studio, or game publisher. Compare supplied visuals directly with published images or footage.

## Record

Match, supporting URL, distinguishing details, timestamps for video. State uncertainty when evidence is incomplete. Do not assign a folder until the source is clear.

## Platform vs inspiration

Treat platform and inspiration as separate facts. Roblox recreation inspired by Jujutsu Kaisen → record `roblox` and `jujutsu-kaisen` separately. If it may be Roblox and unconfirmed, ask the user directly before filing.
