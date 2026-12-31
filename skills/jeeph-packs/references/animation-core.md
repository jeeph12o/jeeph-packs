# Animation core

When making an animation, [ask for missing creative choices](../SKILL.md#ask-before-making-an-animation) before designing the shot, even when a specialist works alone. Reuse the brief from any earlier handoff.

## The 12 principles of animation

Read the [12 principles guide](../../jeeph-animation-packs-direction/references/12-principles.md) once per task. Apply the relevant principles to each animation, model, shot plan or review, including work done by a single specialist.

**The brief comes first.** Preserve the chosen character, rig, style, performance, timing, format and sound requirements. Choose poses, shots and sounds for the current project.

### Build the beat

Name the change a viewer should notice. For example, “She saves the spool, but the thread slips over the edge.” Give each beat one main focus. Use the principles to solve the shot; apply only the passes relevant to the request.

| Pass | Principles | Decision and test |
| --- | --- | --- |
| Design the key image | 3. Staging · 11. Solid drawing · 12. Appeal | Distinguish the character by shape and posture. Pick an angle that separates the acting limb, its target and the support. Check the silhouette small and the balance from a second view. |
| Block the action | 2. Anticipation · 4. Straight ahead action and pose to pose · 9. Timing | Pin the decision, contact and changed state. Vary the wait separately from the length of the accent. Flip the keys in order. Animate loose details straight ahead once their attachments work. |
| Show force and direction | 1. Squash and stretch · 6. Slow in and slow out · 7. Arcs · 10. Exaggeration | Trace the hips and leading tip. Compare spacing into a pause with spacing into an impact. Push one bend, extension or hold. Preserve volume, planted contacts and deliberate hard stops. |
| Finish the reaction | 5. Follow through and overlapping action · 8. Secondary action | Offset the stops of the body and loose parts. Give the free hand or gaze a reason to move. Hide each extra action and check that restoring it adds attitude without obscuring the result. |

Before setting curves, flip the key poses. Can a viewer identify the intention, the force or contact that changes things, and the result? If the idea is unclear, revise the first ambiguous pose or camera angle.

## Blender animation

Carry the chosen poses, supports and cue times into [Blender animation](blender/animation.md) when planning, keying or reviewing Blender motion. Use only the checks that fit the task. A written plan can describe a test without opening a scene.

| Shot problem | What to do in Blender | What to verify |
| --- | --- | --- |
| The intent disappears between poses | [Block the performance](blender/animation.md#block-the-performance). | Hide controls in the shot camera. Check depth and balance in a second view. |
| A foot slides or a hand slips | [Choose controls and contact space](blender/animation.md#choose-controls-and-contact-space). For a prop, [pose the grip](blender/animation.md#pose-a-grip). | Track the touching patch relative to its support through the hold, switch and release. |
| A run floats or hitches | [Build a run cycle](blender/animation.md#build-a-run-cycle). | Check loading, push-off, clearance and the return to each support with travel applied once. |
| A linked part moves twice or detaches | [Separate driven motion from acting](blender/animation.md#separate-driven-motion-from-acting). | Move one input. Inspect the hinge, attachment and free end separately. |
| Smoothing changes weight or rhythm | [Check curves and playback](blender/animation.md#check-curves-and-playback). | Compare the block and final motion at the same rate. Step through contacts and the actual loop boundary. |

If a held pose fails, [isolate the rig or mesh problem](../../jeeph-animation-packs-character-model/references/blender/rigging-and-hands.md#find-the-failing-layer) on the selected asset. For live work use the [direct Blender MCP workflow](../SKILL.md#blender-mcp-workflow). For visual delivery follow the [render contract](blender-3d-render-contract.md).

## Coordinate the shot

Use one timeline with the actual frame rate, first frame and audio origin. Carry each decisive beat through the applicable columns of `frame or time | pose and support | angle or cut | visible effect | sound or silence | check`. Reuse the project's existing cue sheet. After a retime, recheck dependent cues against the new picture.

- **Performance:** Show what changed for the other character or object. For a group, choose who leads and who reacts next.
- **Camera and editing:** Try a held view first. A move or cut should reveal a relationship, shift attention or show a consequence.
- **World and effects:** Establish the origin, path, limit and changed state. Check the action with trails and flashes hidden.
- **Sound:** Choose what the listener should notice. Keep proposed cues, measured events and listening judgments separate.
- **Character and rig:** Check the hardest pose before polishing geometry. Match tests to the actual rig.
- **Shorts:** Compare the opening, first clear action and payoff at phone size. For loops, compare position, motion and sound across the actual last and first frames.

### Return to an earlier action

When a scene repeats across edits, choose a shared pose and a later consequence. Record both frame rates and the frame of the shared pose in each edit. For equal playback speed, transfer each later mark with `target_start + round((source_frame - source_start) × target_fps / source_fps)`. Round once per mark. Check the intervening path and the first witness reaction. If the brief calls for a new point of view or a retime, mark where the two versions should diverge.

## Example: catch a rolling spool

Original timing exercise, 24 fps, frames 0 to 35. Hold a side view with the workbench edge and the character's feet visible. A bright spool against a quiet background gives the eye a target. The sound cues are proposals.

| Frames | Body and object | Camera, effects and sound |
| --- | --- | --- |
| 0 to 7 | The spool rolls right. The head turns before the chest. | Leave a gap between the spool and the edge. Try a soft wooden roll. |
| 8 to 15 | The figure plants a foot and sweeps a hand ahead of the spool. | Keep the palm clear of the torso. Let the gap close in view. |
| 16 | The spool meets the palm. The hand stops. | Hold the angle. End the roll and try one dry tap. At 48 kHz with a shared zero, the picture marker is sample frame 32,000. |
| 17 to 25 | The elbow yields. The loose thread falls over the edge. | Keep the spool still against the hand. Let the thread draw attention down. |
| 26 to 35 | The figure looks down and holds. | Keep the reaction quiet. Check that the hanging thread survives the crop. |

## Review

Review the action at delivery speed with sound and effects off, then restore the intended layers. For a sound-led beat, check the cue and response together. Fix the first unclear frame and replay the affected interval. Report only the checks actually performed.
