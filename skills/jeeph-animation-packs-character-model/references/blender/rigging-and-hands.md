# Blender rigging and hands

Use this guide for a missing capability or a failed pose. Begin with the requested design, the selected asset and [the 12 principles](../../../jeeph-packs/references/animation-core.md#the-12-principles-of-animation). Keep shot timing, switches and motion tests in [Blender animation](../../../jeeph-packs/references/blender/animation.md). Test changes on a copy. Preserve the original rest pose, control names, bindings and existing actions.

## Find the failing layer

Try neutral, a moderate bend, the hardest required pose and a return to neutral. Inspect the controls, bones and visible mesh separately. Start with the first failure.

| What fails | What to inspect | Retest |
| --- | --- | --- |
| A control moves but the joint stays put or moves twice. | Trace the active IK/FK mode, parent space, target, constraint influence and driver input. Check for two paths applying the same motion. | Move the root alone, then the control alone. Each part should follow its intended owner once. |
| An elbow pivots off the joint or a knee flips. | Inspect the joint center in two views, bone roll, local axes, initial bend, pole and which bones the chain includes. | Compare the shallow bend with the deepest load and the return. Check both sides after mirroring. |
| Bones follow but a sleeve pulls the torso or the elbow collapses. | Check the Armature modifier, deform groups, unexpected weights and geometry at the crease. Hide bones to inspect the evaluated surface. | Adjust one influence region. Check the inside fold, outside volume, opposite limb and neutral reset. |
| A hand poses correctly alone but slips on a moving handle. | Check [contact space and switching](../../../jeeph-packs/references/blender/animation.md#choose-controls-and-contact-space) while moving the parent. | Compare the same pad against the handle throughout the hold before changing weights. |

## Fit the skeleton and bind

1. **Place the pivots.** For a new figure, fit the pelvis and spine, then one limb chain. Place the shoulder, elbow and wrist from the front and check depth in profile. Repeat for hip, knee and ankle. Keep a slight bend toward the intended side when the design allows. Parent the hand to follow the forearm and branch the digits from the hand.
2. **Check the other side.** Confirm the center plane, side suffixes and local bend axes before using Symmetrize on a symmetric design. Compare the mirrored bends independently. Preserve deliberate asymmetry.
3. **Bind for the material.** A rigid plate can follow a bone through bone parenting or through an Armature modifier with a single full-weight deform group. Use one route. For a continuous mesh, automatic weights can start the bind. Check neighboring influences through a bend and a twist. Remove stray influence and normalize the affected deform weights while respecting locked groups.
4. **Limit the solver.** Choose the IK end target, pole and chain length to move only the intended segments. Keep the target and pole independent of the chain they solve. Offset the body while holding the endpoint. Check the bend from the side and front and compare the stretch setting with the intended limb length.

## Build a hand for the required grip

- **Palm:** Compare palm, back, edge and closed-hand views. Block a shallow curved mass tapering to the wrist. Place the thumb base off the finger plane. Look down the fingers to check the knuckle arch. Leave room between the thumb pad and outer palm to cup the target prop.
- **Digits:** Start with simple tapered segments. Vary lengths, spread and the knuckle line to suit the design. Check the webbing from both sides. Bring the thumb across the palm toward the index pad, then test a wider grip. Refine fingertips, nails and folds after those shapes work.
- **Deformation:** Provide enough geometry around webs and flexion creases for the required poses. Test the bound hand at rest, pointing, pinching, making a fist and gripping a prop of known size as needed. Check for fused webs, collapsed pads, buried tips and a clean reset. On block or mitten hands test the designed silhouette and contact plane.

## Set up finger controls

Fit one chain through the joint centers in palm and edge views. Test local flexion before duplicating it. For coupled curl, a downstream bone can use Copy Rotation on the preceding bone's local flexion. Check the target and owner spaces, axis, sign, roll, mix mode and influence. The hand tutorial uses local Z. Choose the actual flexion axis on this rig. Keep spread and thumb opposition adjustable.

Test one digit, a group curl and a group curl with one finger extended. If the tip over-curls, isolate inherited motion and the copied rotation. If a pad needs independent placement, expose an override or reduce coupling. Give Direction the control names, neutral values and tested limits for [posing a grip](../../../jeeph-packs/references/blender/animation.md#pose-a-grip).

## Mechanical links and flexible parts

Place pivots at physical hinges. Check the distance between hinges on each rigid piece through the full bend. Let a cable flex between moving mounts while each end stays anchored. Inspect the tightest fold for intersections. Distinguish root, end targets and poles with clear control shapes. Test each control in isolation.

For a driver, trace the variable, source bone or property, transform channel, space and receiving property. Verify known inputs through the intended range and back to neutral. Resolve missing targets or expression errors first. Give the verified input and range to Direction for [mechanical motion](../../../jeeph-packs/references/blender/animation.md#separate-driven-motion-from-acting).

## Local Blender examples

These samples identify the supplied tutorials. Control names, axes and field values describe the demonstrated rigs.

| File | What to inspect |
| --- | --- |
| `3D Rigging is Beautiful, Here's How It Works!.mp4` | At 00:30 distinguish skeletons, skins and controls. Check the upper arm, forearm and hand hierarchy at 01:50, joint axes at 03:24, rigid and flexible figures at 04:08, elbow weights at 04:47 and the distorted forearm at 06:29. Compare the FK, skinned and IK chains at 11:23 with the switch at 11:35. |
| `Character Rigging in Blender _ Easy Setup for Beginners.mp4` | Check the arm at 03:13, Symmetrize at 04:24, both arms at 04:30, leg views at 04:52 and 04:57, automatic weights at 06:03 and the bent mesh at 07:26. Compare the reaches at 08:10 and 08:43. |
| `How to Rig ANYTHING in Blender!.mp4` | The robot's selected group is `Head` at 03:53. The weight field reads 1.000. At 11:01 the human rig shows `IK.L`, pole `PV.L` and chain length 2. Compare cable weights at 23:53 with the bent linkage at 26:46. The driver panel at 34:59 reports an invalid expression. Treat it as a troubleshooting example. |
| `Blender Quick Hand Rigging.mp4` | Compare the chain at 00:30 and 00:48. At 01:00 and 01:48 the overlay specifies the preceding bone, Z axis and local spaces for target and owner. Inspect thumb placement at 02:12 and 02:30, then the grouped curl at 03:36. |
| `Sculpting Hands Is SOO EASY _ Blender Tutorial.mp4` | Compare reference views at 00:18, palm mass at 06:42, finger layout at 08:12 and 12:18, thumb at 16:48, tips at 24:12, pads at 26:54, finger roots at 29:06 and the finished hand at 35:36. |
