# Alan Becker and the 12 principles of animation

Use both foundations for every Jeeph animation, model, shot plan and review. Read the [12 principles guide](../../../jeeph-animation-packs-direction/references/12-principles.md) once per task. Apply the relevant lessons from the study of [Alan Becker's published animations](https://www.youtube.com/@alanbecker) to the same decisions. A specialist working alone uses the same process for its part of the shot.

**The brief comes first.** Preserve the chosen character, rig, style, performance, timing, format and sound requirements. For a new design with no visual brief, start with an original, simple stick figure. For an existing design, carry the clarity of the pose, weight and action into its own proportions. Treat source frames as examples. Choose timing, characters, shots and sounds for the current project.

## Build the beat

Name the change a viewer should notice. For example, “She saves the spool, but the thread slips over the edge.” Give each beat one main focus. Use the principles to solve the shot; apply only the passes relevant to the request.

| Pass | Principles | Decision and test |
| --- | --- | --- |
| Design the key image | 3. Staging · 11. Solid drawing · 12. Appeal | Distinguish the character by shape and posture. Pick an angle that separates the acting limb, its target and the support. Check the silhouette small and the balance from a second view. |
| Block the action | 2. Anticipation · 4. Straight ahead action and pose to pose · 9. Timing | Pin the decision, contact and changed state. Vary the wait separately from the length of the accent. Flip the keys in order. Animate loose details straight ahead once their attachments work. |
| Show force and direction | 1. Squash and stretch · 6. Slow in and slow out · 7. Arcs · 10. Exaggeration | Trace the hips and leading tip. Compare spacing into a pause with spacing into an impact. Push one bend, extension or hold. Preserve volume, planted contacts and deliberate hard stops. |
| Finish the reaction | 5. Follow through and overlapping action · 8. Secondary action | Offset the stops of the body and loose parts. Give the free hand or gaze a reason to move. Hide each extra action and check that restoring it adds attitude without obscuring the result. |

## Coordinate the shot

Use one timeline with the actual frame rate, first frame and audio origin. Carry each decisive beat through the applicable columns of `frame or time | pose and support | angle or cut | visible effect | sound or silence | check`. Reuse the project's existing cue sheet. After a retime, recheck dependent cues against the new picture.

- **Performance, lessons 01 to 05:** Use [timing, acting, weight, fights and groups](../../../jeeph-animation-packs-direction/references/alan-becker/performance.md). Show what changed for the other character or object. For a group, choose who leads and who reacts next.
- **Camera and editing, 06 to 08:** Use [camera position, motion and cuts](../../../jeeph-animation-packs-production/references/alan-becker/scene-and-sound.md#06-camera-position). Try a held view first. A move or cut should reveal a relationship, shift attention or show a consequence.
- **World and effects, 09 to 12:** Use [power rules, effects and interactions](../../../jeeph-animation-packs-production/references/alan-becker/scene-and-sound.md#09-power-rules). Establish the origin, path, limit and changed state. Check the action with trails and flashes hidden.
- **Sound, 13 and 14:** Use [sound effects](../../../jeeph-animation-packs-production/references/alan-becker/scene-and-sound.md#13-sound-effects-from-picture) and [sync and mixing](../../../jeeph-animation-packs-production/references/alan-becker/scene-and-sound.md#14-synchronization-and-mixing). Choose what the listener should notice. Keep proposed cues, measured events and listening judgments separate.
- **Character and rig, 15:** Use [silhouette and prop checks](../../../jeeph-animation-packs-character-model/references/alan-becker/stick-figures.md) and [support and reach](../../../jeeph-animation-packs-character-model/references/alan-becker/support-and-reach.md). Check the hardest pose before polishing geometry. Match tests to the actual rig.
- **Shorts, 16:** Compare the opening, first clear action and payoff at phone size. In [Arm Wrestling](https://www.youtube.com/watch?v=Dz3za8cdwqM&t=6s), a wider view brings the witnesses back. Check that the hand, target and reaction survive the crop. For loops, compare position, motion and sound across the actual last and first frames. If the optional `jeeph-packs-social` study is present, its 61 frame pairs offer more examples. No account setup is needed to plan a shot.

### Return to an earlier action

When a scene repeats across edits, choose a shared pose and a later consequence. Record both frame rates and the frame of the shared pose in each edit. For equal playback speed, transfer each later mark with `target_start + round((source_frame - source_start) × target_fps / source_fps)`. Round once per mark. Check the intervening path and the first witness reaction. If the brief calls for a new point of view or a retime, mark where the two versions should diverge.

In the [14-episode Animator vs. Animation study](https://www.youtube.com/playlist?list=PL7z8SQeih5AfL0gwMqD80TwO79TvosRHR), compare the step out of the bright opening and the arrival of the witness at right: [The Virus, 06:26](https://www.youtube.com/watch?v=3hgrw7QQpnE&t=386s), [The Chosen One's Return, 00:25](https://www.youtube.com/watch?v=dL8F0B8Hj0o&t=25s) and [The Flashback, 05:39](https://www.youtube.com/watch?v=_vfSvckpQWo&t=339s). The measured span from frame 8128 to 8212 in episode 7 takes 84 intervals at 24000/1001 fps. In episode 6 it runs from 768 to 873, 105 intervals at 30000/1001 fps. Both last 3.5035 seconds. Copying the shorter count into episode 6 would put the endpoint 0.7007 seconds early.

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
