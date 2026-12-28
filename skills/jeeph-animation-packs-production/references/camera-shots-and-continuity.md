# Camera shots and continuity

Use camera placement and framing to guide attention, establish space, and shape the viewer's emotional distance. Choose a shot for the beat's purpose; each additional angle should reveal useful information or change how the beat feels.

This guide adapts Full Time Filmmaker's [12 Camera Angles to Enhance Your Films](https://youtu.be/SlNviMsi0K0) (2020) for animated Blender scenes. Its examples and timestamps are pointers, and its suggestions are starting points. Framing conventions and emotional effects depend on context.

## Separate shot size, viewpoint, and relationship

- **Shot size** describes how much of a subject is in frame: wide, full-body, medium, or close-up.
- **Viewpoint** describes where the camera is: low, high, level, or rolled.
- **Relationship** describes whose view or position the shot uses: over-the-shoulder, point of view, or cutaway.

These choices can be combined. A low-angle close-up and a high-angle wide shot produce different scale and emotional effects; the label alone does not decide what the viewer feels.

## Twelve useful choices

| Choice | Tutorial | Use it to… | Watch for… |
|---|---:|---|---|
| Wide / establishing | [00:57](https://youtu.be/SlNviMsi0K0?t=57) | Establish location, spatial relationships, and a character's scale within the scene. A distant subject and open space can support loneliness or insignificance. | Preserve the negative space that carries the meaning; avoid unnecessary tracking when distance or isolation is the point. The tutorial's lonely-walk comparison shows how following the character throughout can weaken that feeling ([05:59](https://youtu.be/SlNviMsi0K0?t=359)). |
| Long / full-body | [01:35](https://youtu.be/SlNviMsi0K0?t=95) | Read the complete pose, travel path, foot plants, and relation to the ground or nearby set. | Keep the body and important contacts in frame through the action. |
| Medium | [01:47](https://youtu.be/SlNviMsi0K0?t=107) | Balance expression, dialogue, and upper-body gesture while retaining some context. | Check that hands and props needed for the beat remain visible. |
| Cowboy / mid-thigh | [02:03](https://youtu.be/SlNviMsi0K0?t=123) | Hold more body language than a medium shot while bringing waist-level action or a prop into view. | The crop should follow the action; avoid cutting through a meaningful hand, prop, or pose. |
| Close-up | [02:15](https://youtu.be/SlNviMsi0K0?t=135) | Emphasize facial expression, intimate dialogue, or an important part of an action. | Use it when the audience should attend closely; make the expression legible at delivery size. |
| Detail / extreme close-up | [02:36](https://youtu.be/SlNviMsi0K0?t=156) | Direct attention to a specific clue, contact, or story-relevant object detail. | Give the detail a clear purpose or payoff. A decorative insert can distract or weaken a deliberate pause. |
| Low angle | [02:56](https://youtu.be/SlNviMsi0K0?t=176) | Make a subject feel imposing, powerful, or larger than its surroundings. A small subject against a monumental environment can instead suggest wonder. | The subject's scale in the composition, lens, and background all affect the result; low placement does not guarantee dominance. |
| High angle | [03:09](https://youtu.be/SlNviMsi0K0?t=189) | Reveal layout or make a subject feel exposed, small, or vulnerable. | Preserve the spatial landmarks the viewer needs to understand the action. |
| Dutch / rolled horizon | [03:16](https://youtu.be/SlNviMsi0K0?t=196) | Signal imbalance, unease, or a world that feels wrong. | Motivate the tilt and use it with intent; an unexplained roll can make the scene feel accidentally misaligned. |
| Over the shoulder | [03:30](https://youtu.be/SlNviMsi0K0?t=210) | Place a foreground character in a dialogue or interaction and give the exchange depth. | Keep both characters' screen positions and eyelines consistent across the reverse shot. |
| Point of view | [03:42](https://youtu.be/SlNviMsi0K0?t=222) | Show what a character sees and make the audience share that viewpoint. | Match the preceding gaze, eye height, and direction; show only information available from that position. |
| Cutaway | [04:03](https://youtu.be/SlNviMsi0K0?t=243) | Briefly leave continuous action to show a reaction, clue, related object, or transition. | Make the insert informative or purposeful. Check the return cut for clear time and action continuity. |

## Plan coverage around the beat

1. **Name the viewer's focus.** Use the Direction beat sheet to identify what changes and when. Production decides how the camera shows it.
2. **Establish geography.** Choose a master or establishing view that makes the subjects, travel path, and important props understandable.
3. **Add only useful options.** For important action, the tutorial's presenter suggests trying for at least five angles ([09:23](https://youtu.be/SlNviMsi0K0?t=563)). Treat this as a coverage prompt, not a quota: keep the angles that reveal different information, a different emotional distance, or a useful edit.
4. **Plan each cut.** Record the incoming and outgoing shot size, camera side, screen direction, eyeline, action phase, and the reason for the cut.
5. **Review the sequence.** Check thumbnail storyboards and playback at delivery speed. A strong isolated frame can still make a confusing sequence.

One possible dialogue set is a wide master for geography, medium singles for gesture and speech, over-the-shoulder reverses for the exchange, and a close-up for a decisive reaction. Add a detail or cutaway only when the story gives it a job.

For a rapid-cut or effects-heavy fight, pair this guide with `jeeph-animation-packs-direction` and its `references/cinematic-fight-performance.md`. Establish fighter positions and the action path in a clear view before using close inserts to emphasize contact. Plan camera travel independently from character root travel; inspect a stable-camera, effects-off pass so a whip, smear, or debris burst does not hide an unclear pose or contact.

## Preserve screen direction

- For a conversation or a character moving between landmarks, imagine a line through the characters or along the travel path. Keep successive cameras on one side of that line so left/right positions and travel direction remain stable ([180-degree rule, 07:35](https://youtu.be/SlNviMsi0K0?t=455)).
- If the camera crosses the line in a continuous move, let the crossing read clearly and establish the new screen direction before cutting to more coverage.
- Cutting directly to the other side can reverse apparent positions or eyelines. Use a motivated crossing or a clear neutral view when a reset is needed.
- When cutting between views of the same subject, seek a meaningful change in both viewpoint and framing. The tutorial gives roughly 30 degrees of camera separation as a rule of thumb and recommends a different shot type as well ([08:50](https://youtu.be/SlNviMsi0K0?t=530)). Treat this as an editing guide for avoiding an accidental jump cut, not a ban on intentional jumps.
- For animated action, compare the character's pose and action phase at the cut. Keep a continuous move on a coherent trajectory, or make a visible change in time deliberate.

## Apply it in Blender

- Name cameras by their shot purpose and keep a shot list with frame ranges. Use camera markers bound to the intended camera at cut frames, or separate shot scenes when their timing or revisions need independent control.
- Decide camera side and framing from the action block. Keep the direction plan's contacts and reaction frames intact while checking that each shot shows the needed information.
- Choose camera position for perspective and focal length for framing. For a dolly, zoom, pan, follow or orbit, use [Camera movement and depth](camera-movement-and-depth.md) to check how the subject and landmarks change within the shot.
- Check every camera across its assigned frame range, especially at the first and last frames and around contacts, turns, and exits. For projected subject bounds, clipping, and safe-area checks, use `blender-camera-framing`.
- Render the cut sequence at the delivery aspect ratio. Inspect the edit at speed for screen-direction changes, lost contacts, repeated framing, and details that attract attention without advancing the beat.

## Review checklist

- Can the viewer tell where the action is and which way each subject is moving?
- Does each shot make the intended subject, contact, expression, or clue easiest to read?
- In an emotional close-up, do the eyes and mouth remain clear under the chosen crop, focus, and lighting?
- Can the viewer track each fighter's screen position and direction after every cut?
- Does a camera move read separately from the character's root travel?
- Do smears, debris, and impact overlays preserve a readable contact and recovery?
- Do dialogue eyelines and screen sides agree across the cut?
- Does each close or detail view earn its emphasis?
- Does the camera movement support the beat's emotion, including deliberate stillness?
- Are the cuts and all important subjects readable at final resolution and aspect ratio?
