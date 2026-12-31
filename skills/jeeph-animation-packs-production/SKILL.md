---
name: Jeeph Animation Production
description: Plan and render Blender 3D shots with the 12 principles of animation. Use for camera angles, framing, tracking, orbits, parallax, close-ups, staging, cuts, continuity, animated Shorts, sound effects, audio sync and mixing, anime environments, props, jiggle physics, rigid bodies, materials, image cards, lighting, god rays, visual effects, compositing, rendering or HyperFrames handoff.
---

# Produce a Blender animation scene

## Animation core

For every production task, including camera-only and sound-only requests, start with the 12 principles of animation in the [shared animation core](../jeeph-packs/references/animation-core.md). Reuse Direction's beat times. Work only on the requested parts.

For motion in Blender, continue to [Blender animation](../jeeph-packs/references/animation-core.md#blender-animation). Use the [shared timing sheet](references/production-brief.md#shared-timing) to check that the camera, effects and sound preserve the contact, release and reaction through cuts and retimes.

Start from the change the viewer needs to see or hear. Keep a stable landmark through the action. Test a side view for clearance, a three-quarter view for depth or separated hands, a high view for layout and a low view for scale. Choose the simplest angle that shows the cause and result. Hold through a weight transfer unless the move reveals something essential.

## Creative direction

When the user requests the study or names Alan Becker or Studio 3D as a production reference, use the relevant [camera, effects and sound lessons 06 to 14](references/alan-becker/scene-and-sound.md).

## Boundaries

- **Character Model** defines the character's appearance, rig, controls, and rig-dependent expressions.
- **Animation Direction** defines performance intention, choreography, poses, timing, contacts, and reactions.
- **Production** defines the scene, environment, camera, lighting, simulations, visual effects, ability rules, sound effects, synchronization, mixing and render/export setup.

## Workflow

1. **Set the delivery contract.** For animation, [resolve the creative brief](../jeeph-packs/SKILL.md#ask-before-making-an-animation) or reuse the handoff. Always use the [Blender 3D render contract](../jeeph-packs/references/blender-3d-render-contract.md) for visual outputs, including direct requests and story handoffs. Record frame rate, frame range, resolution, aspect ratio, renderer, output path, audio needs, and any delivery format. State technical defaults and any creative choices the user delegated.
   - For recording a take, planning Foley or checking a mix against picture, use [StudioBinder: sound for animation](references/studiobinder/sound-for-animation.md).
2. **Gather the handoff.** For character shots, use the asset and control notes from `jeeph-animation-packs-character-model` and the beat sheet or shot plan from `jeeph-animation-packs-direction`. For animated or heavily edited fight references, use Direction's `references/cinematic-fight-performance.md` to separate the performer path from camera movement, cuts, and effects. For a set alone, record the intended views and a known dimension. Mark assumptions.
3. **Lay out the scene and coverage.** Establish scale, ground, travel space, props, and environment.
   - For a rope swing or isolated inverted turn, use [removable swing guides](references/animezang/rope-swing.md) to review the contacts and deliver a clean character layer.
   - For a side tracking shot that cuts to a stop, use [Jujutsu Kaisen paired walk coverage](references/jujutsu-kaisen/paired-walk.md).
   - Choose shot sizes, angles, coverage and cuts with [Camera shots and continuity](references/camera-shots-and-continuity.md).
   - To build a shot list or compare a single take with inserts and reverses, use [StudioBinder: shot planning and coverage](references/studiobinder/shot-planning-and-coverage.md).
   - For lens and sensor matching, focus pulls, camera supports, tracking between subjects or a dolly zoom, use [StudioBinder: lenses and camera movement](references/studiobinder/lenses-and-camera-movement.md).
   - For a moving shot, sliding scenery, flat depth or a drifting subject, use [Camera movement and depth](references/camera-movement-and-depth.md). Identify what should stay in frame and which landmark will show the move.
   - For an anime background, matching a reference camera or building repeated set pieces, use [Anime environment blockout](references/anime-environment-blockout.md). Check framing and contact surfaces before detailing.
4. **Design effects and abilities.** Show the origin, path, contact and lasting change. Specify the limit or counter. For desktop or block interactions, track the pointer, pivot or supporting cell. Add trails, contact accents and residue separately. Shorten residue if it suggests a second hit or hides the recovery.
   - For jiggle physics on hair, props or accessories, follow [the rigid body setup](../jeeph-animation-packs-character-model/references/floppy-jiggle-rig.md#set-up-the-simulation) using Character Model's handles. Check the swing and settle against Direction's cues before baking.
5. **Build the look.** Choose [lighting and materials](../jeeph-packs/references/blender-3d-render-contract.md#lighting-and-materials) for the scene. Preserve existing art direction. Apply [Environment Shading and Finishing](references/anime-environment-shading-and-finishing.md) to every shot. When the shot calls for [volumetric god rays](references/anime-environment-shading-and-finishing.md#volumetric-god-rays), compare haze off and on at fixed exposure. Check contact shadows, faces, silhouettes, lettering and movement in the camera view.
   - For set dressing, motivated light or matching faces across locations and reverses, use [StudioBinder: set design and lighting](references/studiobinder/set-design-and-lighting.md).
6. **Spot and mix sound when in scope.** Respect silent briefs. Choose the listener's position, the material in contact and the action worth accenting. Try a continuous background, a short contact and a distinct recovery only where each helps. Leave space for dialogue and deliberate pauses.
   - Reuse approved project audio. For each missing effect, [search Myinstants first and confirm the exact button](../jeeph-packs-train/references/source-verification.md#myinstants-confirmation) when browsing is allowed. For offline work, confirm a local recording by path. If no match works, offer a link, file or generation. [Ask before every generation attempt](../jeeph-packs-train/references/training-rounds.md#generation-approval), including retries and variations. Wait for explicit approval for that one effect.
   - Mark the picture event first. Check pre-roll, fades, duplicate audio and headroom. Keep audible onset, peak and energy crest distinct. Set offsets from the project's clock and recorded material.
   - Compare at matched loudness in context and in mono. Check the result against delivery specs. Without playback or listening evidence, label proposed cues and pending checks explicitly. Sound planning requires no extraction or download.
7. **Validate the scene.** Check frame range, camera cuts, timing, contacts, collisions, effect visibility, lighting, and render settings. First inspect the body action with a simple camera and effects disabled; then review the complete cut sequence at delivery speed and confirm that camera and effects preserve the action's direction, contacts, and timing. For an emotional close-up, check expression, eye light, contrast, focus, and facial readability at delivery size.
   - For animated Shorts, test the first visible task and final change in the phone crop. Recheck the actual cut and audio tail for a loop.
   - For retiming, eye trace, transitions, split screens, sound bridges or subtitle readability, use [StudioBinder: editing and subtitles](references/studiobinder/editing-and-subtitles.md).
8. **Deliver honestly.** Save the editable `.blend` and rendered media at the agreed paths. For visuals, report the look, engine, file paths, proof frames, shadows and any atmosphere checks. Report what was rendered, what was heard and what remains unverified.

For a reusable shot brief and ability-system worksheet, use [Production brief](references/production-brief.md). For facial intent and expression changes, use the [facial expression acting guide](../jeeph-animation-packs-direction/references/facial-expression-acting.md). For Blender subject bounds and camera-fit checks, use `blender-camera-framing`. For performance intention, pose, and timing, use `jeeph-animation-packs-direction`.

## HyperFrames video handoff

When the requested deliverable includes an editable HTML-timeline video, use the `hyperframes` skill before creating or editing its composition. Keep Blender responsible for rigged character animation, environments, and 3D renders; pass the approved media, frame rate, trims, and effect/cut cues to HyperFrames for timed assembly, graphics, and final video validation. Keep media paths inside the HyperFrames project and follow its render contract.
