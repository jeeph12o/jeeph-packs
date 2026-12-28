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

## Text or images

Extract specific terms, credits, or descriptions. Search with `browser` and `last30days` using distinctive clues (emblems, costumes, move names, interface text). Prioritize the original creator, studio, or game publisher. Compare supplied visuals directly with published images or footage.

## Record

Match, supporting URL, distinguishing details, timestamps for video. State uncertainty when evidence is incomplete. Do not assign a folder until the source is clear.

## Platform vs inspiration

Treat platform and inspiration as separate facts. Roblox recreation inspired by Jujutsu Kaisen → record `roblox` and `jujutsu-kaisen` separately. If it may be Roblox and unconfirmed, ask the user directly before filing.
