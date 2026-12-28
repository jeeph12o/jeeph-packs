---
name: Jeeph Animation Production
description: Plan Blender scenes, shot coverage and continuity across cuts. Stage readable facial expressions and dialogue close-ups through camera, lighting and composition. Design or review 2D and 3D camera movement, tracking, orbits and parallax. Build anime environments and modular props from references. Handle rigid body simulations for jiggle physics, materials, image cards, lighting, effects, compositing, Blender render delivery, and HyperFrames video handoff.
---

# Produce a Blender animation scene

Use this skill to build a set from a shot brief or stage a character performance in a renderable scene. This guide contains no bundled runtime code or assets.

## Boundaries

- **Character Model** defines the character's appearance, rig, controls, and rig-dependent expressions.
- **Animation Direction** defines performance intention, choreography, poses, timing, contacts, and reactions.
- **Production** defines the scene, environment, camera, lighting, simulations, effects, ability rules, and render/export setup.

## Workflow

1. **Set the delivery contract.** Record frame rate, frame range, resolution, aspect ratio, renderer, output path, audio needs, and any delivery format. State defaults when the user leaves a choice open.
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
4. **Design effects and abilities.** Define what triggers an effect, where it starts, how it travels or grows, when it contacts, how it ends, and what limits or counters it. Coordinate effect cues with the performance's cast, contact, reaction, and recovery frames.
   - For jiggle physics on hair, props or accessories, follow [the rigid body setup](../jeeph-animation-packs-character-model/references/floppy-jiggle-rig.md#set-up-the-simulation) using Character Model's handles. Check the swing and settle against Direction's cues before baking.
5. **Build the look.** For repeated geometry, grass, anime materials, signage, image cards, lighting, focus or compositing, follow [Anime environment shading and finishing](references/anime-environment-shading-and-finishing.md). Check that atmosphere, simulations and effects preserve faces, contacts, silhouettes and target movement.
   - For set dressing, motivated light or matching faces across locations and reverses, use [StudioBinder: set design and lighting](references/studiobinder/set-design-and-lighting.md).
6. **Validate the scene.** Check frame range, camera cuts, timing, contacts, collisions, effect visibility, lighting, and render settings. First inspect the body action with a simple camera and effects disabled; then review the complete cut sequence at delivery speed and confirm that camera and effects preserve the action's direction, contacts, and timing. For an emotional close-up, check expression, eye light, contrast, focus, and facial readability at delivery size.
   - For retiming, eye trace, transitions, split screens, sound bridges or subtitle readability, use [StudioBinder: editing and subtitles](references/studiobinder/editing-and-subtitles.md).
7. **Deliver honestly.** Save the editable scene and requested renders at the agreed paths. Report what was rendered and what remains unverified.

For a reusable shot brief and ability-system worksheet, use [Production brief](references/production-brief.md). For facial intent and expression changes, use the [facial expression acting guide](../jeeph-animation-packs-direction/references/facial-expression-acting.md). For Blender subject bounds and camera-fit checks, use `blender-camera-framing`. For performance intention, pose, and timing, use `jeeph-animation-packs-direction`.

## HyperFrames video handoff

When the requested deliverable includes an editable HTML-timeline video, use the `hyperframes` skill before creating or editing its composition. Keep Blender responsible for rigged character animation, environments, and 3D renders; pass the approved media, frame rate, trims, and effect/cut cues to HyperFrames for timed assembly, graphics, and final video validation. Keep media paths inside the HyperFrames project and follow its render contract.
