---
name: Jeeph Character Model
description: Design and rig Blender characters using the 12 principles of animation. Use for stick figures, silhouette and proportion work, model construction, rig controls, support and reach, B-Bone rigs for floppy parts and jiggle physics, facial controls, lip-sync rigs and visemes, deformation checks, asset documentation or HyperFrames handoff.
---

# Build a reusable character model

## Animation core

Follow the [shared animation core](../jeeph-packs/references/animation-core.md) even when working alone. Apply the 12 principles of animation first. Begin with the supplied files and requested design. For an original character, choose a silhouette, proportions and colors that suit the brief. Make the attitude readable at thumbnail size.

For motion tests, continue to [Blender animation](../jeeph-packs/references/animation-core.md#blender-animation). Check joint movement, support, reach and prop contact on the selected rig. Preserve the existing face, materials, control names and hierarchy when adapting a model.

Choose character shapes and materials to suit the design, reference and scene. Pass presentation lighting and renders to Production. Keep supplied rigs and their materials intact.

## Creative direction

For an explicitly requested Alan Becker study or Studio 3D rig check, use [silhouette, joint, prop and export checks](references/alan-becker/stick-figures.md) and [support and reach, lesson 15](references/alan-becker/support-and-reach.md). Reserve Studio 3D control names, dimensions and test values for those rigs.

## Optional character models

Use the character file the user selects. For Jeeph, check the [Roblox model index](references/roblox/models.md) for an existing installation. If missing, offer the optional Jeeph Model Pack or ask for a local path. Skip downloads for planning and for users working with their own rigs. For other characters, request a model the user has rights to use. If Blender is unavailable, work from supplied previews and flag any model checks still needed.

## Boundaries

- **Character Model** owns appearance, geometry, materials, rig structure, controls, and rig-dependent expressions.
- **Animation Direction** owns acting, choreography, pose choices, timing, and performance review.
- **Production** owns the scene, camera, lighting, environment, effects, power systems, and render delivery.

## Workflow

For a supported swing, inverted tuck or grip transfer, run the [rope swing pose tests](references/animezang/rope-swing.md) on the selected rig.

1. **Confirm the asset brief.** Identify style, proportions, intended actions, required views, Blender version, file format, and delivery path. Ask only for details that change the model or rig.
2. **Inspect the source.** Review the existing file and its collections, object names, materials, scale, origin, and rig before editing. Preserve source structure where practical. Do not clear or overwrite an existing scene without an explicit request.
3. **Establish the silhouette.** Check front, side, and three-quarter views. Resolve proportion, balance, and readable negative space before adding small details.
4. **Build for the intended motion.** Keep pivots and control names understandable. Add only the joints, constraints, facial controls, and secondary controls needed for the requested actions. For a fight-capable rig, support a grounded guard, deep evade, long lunge, torso turn, contact, recoil, fall, and recovery without turning speed smears or impact shapes into rig controls.
   - For skeleton fitting, binding, IK, mechanical links, hand sculpting or finger controls, use [Blender rigging and hands](references/blender/rigging-and-hands.md). When a pose fails, isolate the control, joint or surface before editing the rig.
   - For speaking or emotionally expressive characters, use the [facial controls and speech pose tests](references/model-rig-review.md#facial-controls) to check brows, eyelids, gaze, mouth and useful combinations. Document the available controls for Animation Direction.
   - For a flexible accessory or a large lock of hair, follow [Floppy and jiggle rigs](references/floppy-jiggle-rig.md). Test the bend by hand before connecting the handles to Production's rigid bodies.
5. **Test representative poses.** Check neutral, crouch, reach, turn, and contact poses as relevant. For action rigs, include anticipation, a long line of attack, an off-balance pose, and a held recovery. Look for joint flips, mesh intersections, foot or hand control drift, facial readability, and unwanted deformation.
   - Compare the deepest bend and longest reach with neutral, then reset. Check limb lengths as well as foot and grip positions. Use knee and spine angles for compression on rigid rigs. After shifting the chest, check the opposite arm and attachments again. Report any reach that needs a step or a revised pose.
   - For a walk with a held prop or sustained lean, run the [Jujutsu Kaisen paired walk rig tests](references/jujutsu-kaisen/paired-walk.md).
6. **Package the handoff.** Save an editable source file at the agreed path and report the Blender version, primary controls, rest pose, known limits, and any external assets.

For a quick validation list, use [Model and rig review](references/model-rig-review.md). For a performance plan, use `jeeph-animation-packs-direction`.

## HyperFrames handoff

When a Blender character will appear in a HyperFrames video, keep the editable model and rig in the Blender source file. Give Production the rendered character footage or image sequence, its frame rate and frame range, and any transparency or camera notes. HyperFrames assembles timed media and graphics; use the `hyperframes` skill for composition authoring and validation.
