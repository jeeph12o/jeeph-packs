# Floppy and jiggle rigs

Source: SouthernShotty, [EASY Floppy & Jiggle Physics Rig in Blender 3D](https://youtu.be/_QY12thfOPc). The tutorial uses Blender's built-in tools. It demonstrates a curved prop and suggests [hair clumps, accessories and backpacks at 10:09](https://youtu.be/_QY12thfOPc?t=609). The shot tests below are Jeeph adaptations.

Use this when one attachment drives one flexible span. A rigid backpack can ride on a flexible strap while the pack keeps its shape. Use cloth for folding fabric or distributed contact. Key the tip by hand when it must hit an exact pose or contact frame.

## Plan the motion

**Animation Direction:** Block the main action first. Name the attachment, the free end, the stop or reversal frame, the largest acceptable swing and the beat by which the motion should settle. For a head turn, the hair root follows the skull; the lock trails, swings past the stop and clears the eyes before the reaction. Compare against the same shot with the lock held still relative to the head.

## Build the bend

**Character Model:**

1. [00:14](https://youtu.be/_QY12thfOPc?t=14) Fit three bones along the part. Connect the long `Body` bone to the tail of the short `Start` bone. Place the head of `End` at the tip of `Body`. Clear the parent of `End` so it can move independently.
2. [01:28](https://youtu.be/_QY12thfOPc?t=88) Set **Bendy Bones → Segments** on `Body` (12 in the demo). B-Bone viewport display helps inspect the curve. In Pose Mode give `Body` a **Stretch To** constraint targeting the same armature, bone `End`. Set both [custom handles at 02:19](https://youtu.be/_QY12thfOPc?t=139) to **Absolute**: `Start` for the start handle, `End` for the end handle.
3. [03:04](https://youtu.be/_QY12thfOPc?t=184) For a new rig, fit the rest curve before binding. Automatic weights are a starting point. Preserve existing bind poses, painted weights and actions on supplied characters. Move and rotate `End` by hand: the base should stay attached and the mesh should bend smoothly through the middle. Check mesh subdivisions and weights if only the bone curves. Reset to rest.

## Set up the simulation

**Production:** Work at shot scale and frame rate. Start at the rigid body cache's first frame. The motion flows from the character control through the proxies to the bones and mesh. Keep the driving control independent of the bones that follow the simulation.

1. [04:24](https://youtu.be/_QY12thfOPc?t=264) Fit two small cube proxies over the handles. Apply rotation and scale to the new cubes. Give both **Active** rigid bodies with **Dynamic** enabled.

   | Proxy | Animated | Motion source |
   |---|---|---|
   | `Rigid-Start` | On | [05:34](https://youtu.be/_QY12thfOPc?t=334) Key the base or let it follow a stable attachment control. |
   | `Rigid-End` | Off | [05:49](https://youtu.be/_QY12thfOPc?t=349) Let physics move the free end. |

2. [05:54](https://youtu.be/_QY12thfOPc?t=354) Select the tip, then the base as active. Use **Object → Rigid Body → Connect** with a **Center** pivot. Choose **Generic Spring** and enable [Angular X, Y and Z at 06:41](https://youtu.be/_QY12thfOPc?t=401). Leave linear springs off. Select the same pair and [connect again at 06:51](https://youtu.be/_QY12thfOPc?t=411) with **Point** at the same center. Keep both constraints: Point holds the joint together while the angular spring pulls the rotation back toward rest.
3. [07:12](https://youtu.be/_QY12thfOPc?t=432) Move, rotate and stop the base. Check that the free cube swings around the joint. For contact between the cubes, [clear Disable Collisions at 07:43](https://youtu.be/_QY12thfOPc?t=463) on **both** constraints. Check collision collections and clear any overlap at rest. The two cubes alone cannot detect intersections along the whole mesh.
4. [08:54](https://youtu.be/_QY12thfOPc?t=534) Return to the initial pose. In Pose Mode add **Child Of** to `Start` targeting `Rigid-Start`, and to `End` targeting `Rigid-End`. Use **Set Inverse** at rest if a handle jumps. Translate the base once and check that the attachment travels the same distance. Double travel usually means the rig inherits the motion twice.

## Tune and verify

Replay from the cache start after each change. Keep the same base motion for each comparison. The tutorial's **Blender 2.8** spring type (`SPRING2`) shows angular stiffness / damping of [10 / 0.5 at 08:05](https://youtu.be/_QY12thfOPc?t=485) and [100 / 1 at 08:41](https://youtu.be/_QY12thfOPc?t=521) on each axis. Treat those as trials. Scale, mass, pivot distance and the timing of the move affect the result.

| Symptom | Change and check |
|---|---|
| Too loose or too rigid | Adjust stiffness on the bending axis. Compare the largest swing after the stop as well as the bend during the move. |
| Keeps bouncing into the next beat | Increase damping in small steps. Check that successive swings diminish and the intended accent survives. |
| Jumps or separates on a fast turn | Check the initial offsets, pivot positions and colliders. Try more Rigid Body World substeps per frame for fast motion and solver iterations for joint drift. Preserve the approved action timing. |
| Tip must clear a face or meet a hand exactly | Keep the driven base. Mute the tip's Child Of on a working copy and key `End` through the required poses. Check the transition into and out of the correction. |

**Jeeph test at 24 fps:** Hold the base through frame 9, translate and tilt it by 17, return to rest by 25 and hold through 96. Check the attachment, first overshoot and last visible swing. On a one-meter test strip in Blender 5.2.1, the 100 / 1 trial swung farther just after the stop but settled faster. Measure both on the actual shot.

**Delivery:** [09:44](https://youtu.be/_QY12thfOPc?t=584) Group the helpers and disable their render visibility. Keep the bodies and constraints in the simulation and confirm the mesh moves in a test render. On a working copy, bake the approved rigid body cache through the shot including any pre-roll. Rebuild it after timing or physics edits. Reopen and compare the stop and settle with the approved preview. Record the driver, settings, cache range and checks in the [production brief](../../jeeph-animation-packs-production/references/production-brief.md). Mark any untested playback or render checks pending.
