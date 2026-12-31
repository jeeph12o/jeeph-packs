# Blender animation

This is part two of Animation Core. Start with [the 12 principles of animation](../animation-core.md#the-12-principles-of-animation). Bring the chosen intent, poses, supports, camera and fixed cues into the relevant checks below. Use the supplied rig, scene units and timing. For live work follow the [Blender MCP workflow](../../SKILL.md#blender-mcp-workflow).

## Block the performance

1. **Mark the change.** Record the first frame and effective rate (`fps / fps_base`). Place timeline markers for the decision, first touch, load, release and reaction as needed. In the Dope Sheet, vary the wait separately from the move. Keep [shared cues](../../../jeeph-animation-packs-production/references/production-brief.md#shared-timing) fixed.
2. **Test the hardest pose.** Identify the root, hips, limb controls, poles, roll controls and switches that affect it. Try the longest reach or deepest compression in profile and through the shot camera. If the held pose fails, [check the controls, bones and skin](../../../jeeph-animation-packs-character-model/references/blender/rigging-and-hands.md#find-the-failing-layer) before adding keys.
3. **Block the whole shot.** On a working copy of the action, use Constant interpolation on the channels being blocked for stepped review. Set [story keys, extremes and breakdowns](../../../jeeph-animation-packs-direction/references/12-principles.md#planning-the-poses) in passes. At each support change show what takes the weight and where it goes next. Fold rigid joints for compression. Keep a deforming surface against its support.
4. **Compare two views.** Hide controls in the shot camera. Use a second view for reach, depth and clearance. A fist that clears the face in profile can still hide the eyes on camera. Fix the first ambiguous pose or angle and keep the block for comparison when smoothing.

## Choose controls and contact space

| Task | Control choice when available | Check the evaluated result |
| --- | --- | --- |
| Swing a free limb | Use forward kinematics (FK). Lead with the upper segment, then shape the bend and the tip. | Trace the wrist or toe through the turn. If it cuts across the intended arc, adjust the breakdown. |
| Plant a foot or brace a hand | Use inverse kinematics (IK). Aim the pole to keep the bend on the intended side. | Shift the body through the deepest load. If a knee snaps straight, check reach and pole alignment. Move the hips or take a step when the target is beyond reach. |
| Hold a moving support | Follow the support's space or compensate in the current space. Identify the patch that touches. | A local key can stay constant while a parent moves. Measure the patch relative to the platform or handle throughout the hold. |
| Change IK/FK mode or parent space | On the switch frame match the incoming controls to the outgoing evaluated pose. Use the rig's snap tools where available. Match the pole or segment rotations as well as the endpoint. | Key the matched controls and switch according to the rig. Keep discrete switches stepped. Compare the frames before, at and after the change for a jump in the silhouette, bend, orientation or grip. |

For a rigid support, evaluate the same physical point each frame in support coordinates: `support_world.inverted() @ point_world`. Compare it with the value at first touch. Use the evaluated contact point on the surface, which can be offset from the control origin. For a locked grip check orientation too. For a roll, test each fixed pivot separately as contact moves from the sole to the ball of the foot and then the toe. Allow intentional sliding.

**Example:** A handle translates 20 cm right without turning. A pad that moves only 17 cm right has slipped back 3 cm. If the handle rotates, compare positions in handle space. A pad can travel on a curved world path while its grip stays fixed.

## Pose a grip

- **Approach:** Aim the gaze or wrist. Open a gap wide enough for the prop. Set the thumb separately and show the leading fingertip in the shot view.
- **Catch:** Place the first touching pad, then curl the other fingers around the surface. Use a group curl for the broad pose and individual digits to close gaps. Check from the side for penetration and from the palm for daylight. On a block or mitten hand, work with the palm plane and wrist angle.
- **Carry:** Choose one driver. A loose prop can follow the first hand; a hand on a driven lever follows the lever. Match a second hand to the same prop. Keep the dependency one-way. Let the elbow or shoulder yield while the grip holds.
- **Release:** Mark the last held frame. Match the pose across any space change, then check the first visible gap and the prop's independent path. For a handoff, verify each grip through the shared hold and check that ownership changes only once.

## Build a run cycle

Choose attitude and cadence from the brief. Mark one foot's contact, the opposite foot's contact and the first foot's return. A typical airborne run has flight between supports. Follow a grounded or stylized reference when requested.

1. **Test the stride.** Pose the lean and opposing arm swing. For a symmetric start, mirror the pose at the opposite contact and repeat the first pose at the closing key. Play the rough cycle. Preserve asymmetry from a load, limp or character choice.
2. **Solve support.** Work one foot through landing, roll, push and recovery. Check the second side, then shape the rise and fall of the hips. Revisit the foot and knee with the hips moving. A planted foot can be stable and still force the supporting knee to pop.
3. **Finish upward.** Carry the turn through the spine. Rotate the chest against the pelvis as the effort requires. Stagger the shoulder, elbow and wrist through the arm swing. Refine the head last, keeping the gaze on target. Check the fist against the face from the front and in profile.

**Changing cadence:** The run tutorial tries 12 frames and then 14. With the first contact on frame 1, a symmetric 12-frame stride places the opposite contact on 7 and the closing key on 13. At 14 frames those move to 8 and 15. Retime both halves, including the pushes and recoveries. Extending the playback range alone can leave a pause at the end.

**Original timing exercise:** At 24 fps, try 16 intervals per stride. Set the closing key on frame 17 and play frames 1 through 16. Adapt the counts to the performance.

| Frames | Body and support | Test |
| --- | --- | --- |
| 1 and 9 | Left then right contact. Bring the opposite arm forward. | Establish the touching patch. Separate the rear foot from the front leg in silhouette. |
| 2 to 3 and 10 to 11 | Hips descend over the supporting leg. The trailing heel folds up. | Check the loaded knee from the front, the planted patch for drift and the passing toe for clearance. |
| 4 and 12 | Drive forward, lift the heel and finish the push at the toe. | Hold the toe on the ground through its final contact. Check that the leg extends without a snap. |
| 5 to 8 and 13 to 16 | Both feet clear. Recover the rear leg, lead with the next knee and descend into contact. | Trace the hips through the apex. Watch for a hovering foot before the next contact, including the wrap to frame 1. |

**Travel and foot slide:** For steady travel, `stride distance = speed × stride intervals / effective fps`. At 3 m/s this gives 2 m per stride, or 0.125 m per frame. With a traveling root and fixed floor, a planted patch stays still in world space. In an in-place cycle it sweeps backward relative to the root. Add forward travel once for the check, or use a floor moving backward at the matching speed. Correct a mismatch during support before adjusting the airborne arc.

For a traveling repeat, add the stride displacement each cycle. In the example, the pose on 17 matches frame 1 relative to a root 2 m farther along. Compare frames 15, 16, 1 and 2 with that offset. Including frame 17 and then replaying frame 1 would repeat the contact.

## Separate driven motion from acting

Move one control at a time. A mechanical leg can pivot with fixed link lengths while a cable flexes between moving fastenings. Check both anchors at each extreme. Test the driver at neutral, an intermediate value, its limit and back at neutral. If a channel already follows a constraint or driver, correct the input before adding keys. For a double transform, [trace the rig](../../../jeeph-animation-packs-character-model/references/blender/rigging-and-hands.md#mechanical-links-and-flexible-parts).

After the body reads, animate a loose tip from its previous position and moving base. Mark the leader's stop, widest overshoot and settle. For simulation, use the [jiggle handoff](../../../jeeph-animation-packs-character-model/references/floppy-jiggle-rig.md#plan-the-motion). To judge a secondary gesture, hide it and replay. Restoring it should add a thought while keeping the main action clear.

## Check curves and playback

- **Time:** Compare the block and interpolated take at the same rate and framing. If an event moved, inspect key times, strip timing and any retime first. Preserve intentional holds, hard impacts and discrete switches.
- **Spacing:** Scrub between the keys. If a planted foot dips below the floor between two good poses, inspect the height curve for overshoot. Try Auto Clamped handles on the affected Bézier keys. If the curve stays level, check the parent, foot roll and IK chain before changing more handles.
- **Path:** In the Graph Editor, adjust only the channels causing the fault. A projectile can keep linear sideways travel while its height reaches a smooth maximum. Flattening both curves can create a pause. Refresh Motion Paths after edits. Check the evaluated hips, wrist or toe at equal intervals, then check again through the moving camera.
- **Continuity:** Compare the last two unique frames and the first two of the next cycle. Check facing, direction and distance traveled against adjacent intervals, accounting for root travel. For a cut check both sides. After a retime check the contact, reaction and any sound together.
- **Result:** Record the first failing frame, visible problem, control or curve changed and replay result. Label checks made from stills and any playback still needed. Use the [shot checklist](../../../jeeph-animation-packs-direction/references/shot-checklist.md) for review and the [render contract](../blender-3d-render-contract.md) for visual delivery.

## Local Blender examples

The times refer to samples from the supplied tutorials. The workflow and 16-interval exercise above are Jeeph Packs applications.

- `Mastering the Blender Run Cycle_ Tips and Tricks for Animators!.mp4`: At 00:30 compare the spacing of the run and walk marks. At 04:36 the rig occupies one view. At 11:59 and 13:21 compare the control view with the clean figure. Contrast support at 16:54 with flight at 19:30. Check the repeated curves and front view at 29:48 and 30:18, the arm near the face at 39:18 and the rendered stride at 45:24 and 45:30.
- For examples of controls, IK/FK switching, hand poses, contact surfaces and mechanical links, see [the five rigging and sculpting tutorials](../../../jeeph-animation-packs-character-model/references/blender/rigging-and-hands.md#local-blender-examples).
