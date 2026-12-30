# Jeeph Packs Train — training question rounds

Use these prompts as a question bank. Follow [Ask interactively in every phase](../SKILL.md#ask-interactively-in-every-phase) for each prompt. Split prompts with several unresolved details into separate questions.

## Start here

- If the lesson is unspecified, ask what to study. Offer Direction and performance, Scene and effects, Sound effects and sync, Character and rigging, or Source verification. Let the user name a different topic.
- Run the [project scan](source-verification.md#project-scan) as soon as the topic is known. List relevant paths and what matched. Ask: “I found [path and detail]. Should I use this project reference alone or also look online for more?” Offer **Use local only (Recommended)** and **Also browse online**. Wait before any web lookup. If several files differ, ask which to use separately.
- When no local match exists, reuse supplied references and follow the search route. Ask for a path, attachment or link only if still needed.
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
- For each [Myinstants effect](source-verification.md#myinstants-confirmation), ask “Is this the right sound for [cue]? [button title] [full Myinstants button URL]” Offer **Yes, use this** and **No, wrong sound**. For a local file without a button, show the filename and path instead. Wait for an explicit answer.
- On rejection or no match, follow [Generation approval](#generation-approval).
- After confirmation, [save the approved Myinstants effect](source-verification.md#save-myinstants-effects-in-the-project). If the task ends at saving the original, skip timing and export questions.
- When the desired output is unclear, ask whether the user wants the original file, timing notes, individual WAVs or a combination. Honor any request for notes only.
- Which time range contains the sound? Accept source timestamps or a scan of the supplied recording.
- For sync to another shot, which frame should the sound land on? Ask for the target frame rate separately if it cannot be read from the shot.

Continue with [Recorded sound effects](source-verification.md#recorded-sound-effects).

### Generation approval

Ask one question for one cue immediately before generating. Describe the proposed sound and method. For example, “For the exam slam, would you like to send a link, attach audio, or let me synthesize one short paper thump locally now?” Offer **Send a link**, **Attach audio**, **Generate once** and **Skip for now**. Accept a URL or file path under **Type your own answer**. Wait for any promised file or link, then confirm the replacement.

Only **Generate once** or an equivalent explicit answer authorizes one attempt at that effect. Ask again before every retry, variation, additional effect or generated layer, including previews and scripted synthesis. Never batch approvals or infer consent from a rejected button, silence, a general production request or earlier approval. If declined or dismissed, leave the cue pending. Obtain separate permission for uploads or cloud processing.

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
