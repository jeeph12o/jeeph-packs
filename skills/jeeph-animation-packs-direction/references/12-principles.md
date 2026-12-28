# The 12 principles in a shot

The times link to Alan Becker's [12 Principles of Animation (Official Full Series)](https://www.youtube.com/watch?v=uDqjIdI4bF4), based on the principles described by Frank Thomas and Ollie Johnston. The shot directions and tests below apply those lessons to drawings, rigs and props. Video timestamps and project frame numbers use separate clocks.

## 1. Squash and stretch · [00:10](https://youtu.be/uDqjIdI4bF4?t=10)

Use shape change to show speed and material. A soft ball flattens broadly; a hard ball can sell the same impact through spacing and a sharp change of direction. Save the longest stretch for the fast approach. Compress on contact or during absorption, then recover.

**Check:** Compare rest, maximum stretch and maximum compression. Keep volume consistent. For a deformable 3D part with local Z scale factor `s > 0`, multiply its rest scale by `(1/√s, 1/√s, s)`. On a rigid block character, get the contrast from folded knees and an extended spine first. Keep the shoes anchored.

## 2. Anticipation · [02:06](https://youtu.be/uDqjIdI4bF4?t=126)

Give the audience a clue and the character a source of force. A glance can direct attention to a handle before the hand moves. A crouch stores the effort for a leap. A large throw can start with a small forward shift before the backswing.

**Check:** Pause before the release. Can a first-time viewer predict the action and its direction? If the surprise is intentional, decide where their eyes should be when it happens.

## 3. Staging · [04:14](https://youtu.be/uDqjIdI4bF4?t=254)

Assign one point of interest to each beat. Use pose, contrast, set dressing, framing and pauses to pass attention from one subject to another. Leave room ahead of a moving figure. Show the whole body for a weight transfer and move closer when the expression carries the story.

**Check:** Shrink the frame and mute the shot. If a bright prop wins over the reaching hand, reduce its contrast or delay its movement. Give the viewer time to register the result before starting a reaction.

## 4. Straight ahead action and pose to pose · [06:33](https://youtu.be/uDqjIdI4bF4?t=393)

Choose **pose to pose** for a destination, contact, acting change or synchronized hit. Decide the result early and work back from it. Choose **straight ahead** for motion whose next shape depends on the last one, such as a splash. Set the broad boundary and duration first so the effect stays in the shot.

### Focus at [08:36](https://www.youtube.com/watch?v=uDqjIdI4bF4&t=516s)

At [08:17](https://youtu.be/uDqjIdI4bF4?t=497) Becker separates a jumping figure from its floppy ears. The [08:36](https://youtu.be/uDqjIdI4bF4?t=516) frame shows a hat lifting clear of the head and a cape trailing. The vocabulary starts at **08:37**. The sequence connects two decisions: **which parts to animate together** and **which poses to solve first**.

| Pass | Decision across the entire shot | Ready to continue when… |
|---|---|---|
| [Keys · 08:40](https://youtu.be/uDqjIdI4bF4?t=520) | Choose the few poses that tell what happens. Pin essential contact frames. | Flipping just these poses reveals the intention and result. |
| [Extremes · 08:50](https://youtu.be/uDqjIdI4bF4?t=530) | Mark the farthest reach, deepest bend or change of direction for each important part. | Range, balance and effort are convincing even in stepped playback. |
| [Breakdowns · 08:54](https://youtu.be/uDqjIdI4bF4?t=534) | Decide how poses connect: which part leads, which side the hand passes on, where weight transfers. | The path and order of movement are clear. A midpoint is only useful if it serves that path. |
| [In-betweens · 08:58](https://youtu.be/uDqjIdI4bF4?t=538) | Fill remaining gaps using spacing, holds or interpolation. | At speed, accents and contacts still occur where the blocking promised. |

A pose can do two jobs: a fingertip touching a target can be both a story key and the farthest reach. A software keyframe can store any of these poses. If a wrist cuts through a cheek, revise the breakdown. If the viewer cannot tell what the character wants, revise the keys or staging.

Once the torso works, advance frame by frame on the loose parts. Keep each attachment at its moving base; use the tip's previous position to decide its drag. On release, a detached object continues along its own path. See [Rio's passes](rio-star-reach.md) for a complete example.

## 5. Follow through and overlapping action · [09:13](https://youtu.be/uDqjIdI4bF4?t=553)

**Drag** is the lag behind a moving leader. **Overlap** gives the parts different starts, turns and stops. **Follow through** carries a part past the leader's stop before settling. Try elbow, forearm, hand in sequence. Give a flexible tip more freedom than a stiff fastening.

**Check:** Step through the stop. Mark the contact, the body settling and the last free part coming to rest. Keep any grip intact. Reduce each successive swing unless a new force enters.

## 6. Slow in and slow out · [11:17](https://youtu.be/uDqjIdI4bF4?t=677)

At equal time intervals, close positions mean slow travel; wide gaps mean speed. Cluster samples near a deliberate pause and spread them through a sweep. In a drawing, favor the slower end with extra in-betweens. In Blender, shape the relevant Bézier handles in the Graph Editor.

**Check:** Look at neighboring positions on both sides of the fastest frame. Smooth accidental jumps in spacing. A falling object should still gain downward speed into a hard floor; let the collision change its velocity.

## 7. Arcs · [12:56](https://youtu.be/uDqjIdI4bF4?t=776)

Trace one landmark at a time. A wrist sweeping around an elbow follows a curve. A ball in free flight can travel steadily sideways while rising and falling under gravity. A head can dip slightly through a turn. Keep straight paths where a rail or a deliberate performance choice calls for them.

**Check:** Use onion skins or refreshed Motion Paths. Follow the hips, leading hand and toe separately. Inspect a corner for a real impact or reversal. Where the joint should swing freely, move the breakdown off the straight chord and preserve limb length.

## 8. Secondary action · [14:37](https://youtu.be/uDqjIdI4bF4?t=877)

Let a smaller gesture reveal how the character feels. The same knock can feel impatient with a clenched free hand or furtive with a glance over the shoulder. A cuff swinging after the knock is physical overlap. The glance communicates intent.

**Check:** Hide the gesture. The knock should still read. Restore it and check that it changes the attitude while leaving the face, contact and important pause visible.

## 9. Timing · [16:10](https://youtu.be/uDqjIdI4bF4?t=970)

Choose how long each action takes. A quick turn can read as alarm; the same poses spread over more time can suggest scrutiny. Compare two durations before adjusting spacing within the chosen duration. At 24 fps, a change from frame 5 to frame 17 takes 12 intervals, or half a second.

**Check:** Mark contact, reaction and sync cues in frames. Drawing on ones changes the drawing every frame; twos hold each for two frames. At fixed playback fps, vary exposure where it helps clarity and preserve the duration of the beat. In Blender the effective rate is `fps / fps_base`.

## 10. Exaggeration · [18:21](https://youtu.be/uDqjIdI4bF4?t=1101)

Name the idea to strengthen: effort, relief, suspicion. Try a deeper bend, sharper turn or longer pause. Fast accents may need a stronger silhouette or an extra frame to register.

**Check:** Compare two takes at delivery speed. Push one variable until the meaning changes or contact breaks, then back off. Keep the smallest change that communicates the intended idea.

## 11. Solid drawing · [19:55](https://youtu.be/uDqjIdI4bF4?t=1195)

Construct the pose with volumes, perspective and a ground plane. Use overlaps to show depth and negative space to separate important shapes. In 3D, inspect the support foot, pelvis and weight shift. Vary paired limbs when accidental symmetry makes a pose look flat.

**Check:** At rest, the body should balance over its support. During a lean or step, identify what catches the weight next. Check a second view for joint flips or penetration, then judge the silhouette from the shot camera.

## 12. Appeal · [21:37](https://youtu.be/uDqjIdI4bF4?t=1297)

Decide what makes this character interesting. Vary the large shapes, emphasize a characteristic proportion and simplify details that hide the expression. With a fixed rig, use posture and gesture to express the same choices.

**Check:** Compare the neutral pose and the reaction at thumbnail size. Can the viewer recognize the character and describe the attitude? If the pose feels generic, try a different distribution of weight before adding decoration.

## Applying the guide in production

In Blender, preview blocking with Constant interpolation on a working copy. Keep a reference preview. Smooth only the channels that need it and compare both versions from the same camera. For a loop, check the gap across the seam against its neighbors. For a hand planted on a moving object, measure drift relative to the object.

These review techniques draw on Harvey Newman's guides to [blocking and polish](https://anim.works/blocking-spline-polish-animation-passes) and [onion skinning and motion paths](https://anim.works/onion-skinning-ghosting-animation). Use the [shot checklist](shot-checklist.md) for a quick pass.
