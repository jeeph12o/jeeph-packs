# Jeeph Packs Train — training question rounds

Use these prompts as a question bank. Follow [Ask interactively in every phase](../SKILL.md#ask-interactively-in-every-phase) for each prompt. Split prompts with several unresolved details into separate questions.

## Start here

- If the lesson is unspecified, ask what to study. Offer Direction and performance, Scene and effects, Sound effects and sync, Character and rigging, or Source verification. Let the user name a different topic.
- If no reference was supplied, ask what they have. Offer Video, Audio recording, Image, Text or link, or No reference yet. Request the actual reference in a follow-up only if it is still missing.
- Suggest the owning skill from the lesson. Ask the user to choose only if the lesson spans owners and their preference affects the result.

## Direction and performance

- Q1 — What is the character's intention in this shot, in one sentence a viewer could infer from the action alone?
- Q2 — At what frame or time does the intention become visible?
- Q3 — What changes after the intention becomes visible?
- Q4 — What are the story keys, extremes, breakdowns, and in-betweens?
- Q5 — What are the contact, release, reaction, and recovery frames?
- Q6 — What is the frame rate and duration?
- Q7 — Should I block the complete action before refining it? (Recommended: yes)
- Q8 — Does this involve facial emotion or an expression change? If yes, plan brows, lids, gaze, mouth, head, and intensity.
- Q9 — Does this involve dialogue or lip sync? If yes, mark speech contacts and stressed vowels in the story keys.
- Q10 — Is there secondary motion (hair, straps, accessories)? If yes, set the swing limit and settle frame.

## Scene, camera, lighting, effects, rendering

- Q11 — What is the delivery contract: frame rate, frame range, resolution, aspect ratio, renderer, output path?
- Q12 — What shot sizes, angles, coverage, and cuts are needed?
- Q13 — Is there a moving shot, sliding scenery, or drifting subject? If yes, identify what stays in frame and which landmark shows the move.
- Q14 — What triggers each effect, where does it start, how does it travel or grow, when does it contact, how does it end, and what limits or counters it?
- Q15 — For jiggle physics on hair, props, or accessories, what are the swing and settle frames?

## Sound effects and sync

Ask only for missing details, one at a time. Skip the motion reconstruction question for sound alone.

- Which sound should we study? Offer examples from the reference, such as a splash, footstep or impact.
- What should the lesson produce? Offer timing notes, individual WAVs, or both. Honor any request for notes only.
- Which time range contains the sound? Accept source timestamps or a scan of the supplied recording.
- For sync to another shot, which frame should the sound land on? Ask for the target frame rate separately if it cannot be read from the shot.

Continue with [Recorded sound effects](source-verification.md#recorded-sound-effects).

## Character, model, rig, deformation, expression controls

- Q16 — What is the style, proportions, intended actions, required views, Blender version, file format, and delivery path?
- Q17 — Does the rig need a grounded guard, deep evade, long lunge, torso turn, contact, recoil, fall, and recovery?
- Q18 — Does the character speak or show emotion? If yes, check brows, eyelids, gaze, mouth, and useful combinations.
- Q19 — Is there a flexible accessory or large hair lock? If yes, follow the floppy and jiggle rig procedure and test the bend by hand.

## Source verification

- Q20 — Can you name the anime, game, or project that produced this material?
- Q21 — Is it possibly Roblox? If the evidence does not establish it, ask before filing.
- Q22 — What distinctive clues (emblems, costumes, move names, interface text) can I search for?
- Q23 — Which jeeph-packs skill owns this lesson, and what is the lowercase hyphenated source folder name?

## Reconstruction choice

- Q24 — Reconstruct from video with motion2code (2D/SVG/GSAP), extract 3D motion with scenario-video-to-motion, or take notes only?

After each answer, pick the next unresolved question whose prerequisites are settled. Once the lesson and destination are clear, ask for confirmation before filing.
