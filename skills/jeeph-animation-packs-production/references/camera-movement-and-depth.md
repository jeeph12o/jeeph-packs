# Camera movement and depth

Use this guide to plan or review movement within a shot. The timestamps point to JTDoesdraw's [Upgrading Camera Movement In 2D Animation](https://youtu.be/cd_mL8ZcLu4). The Blender instructions and worked example apply those lessons to production.

## Choose the move

Name what the viewer should discover and the frame when it must read. Try a still composition first. A full orbit can require redrawing every visible surface, shadow and overlap. When a cut, short follow or modest zoom conveys the same beat, use the simpler option ([03:10](https://youtu.be/cd_mL8ZcLu4?t=190)).

| Purpose | Camera action | What should change on screen |
|---|---|---|
| Approach a subject | Dolly in at a fixed focal length. | Near forms enlarge proportionally faster than distant ones ([00:09](https://youtu.be/cd_mL8ZcLu4?t=9), [02:15](https://youtu.be/cd_mL8ZcLu4?t=135)). A fixed-position zoom magnifies the whole view by the same factor. |
| Follow travel | Truck sideways with the subject. Choose a screen position that leaves room ahead. | Stationary scenery passes in the opposite direction. A nearby post passes faster than a distant roof ([02:06](https://youtu.be/cd_mL8ZcLu4?t=126), [03:48](https://youtu.be/cd_mL8ZcLu4?t=228)). |
| Redirect attention | Pan from a fixed position. | The viewing direction and vanishing points change. A pure pan produces no depth-dependent parallax. |
| Reveal another side | Orbit around a pivot while turning to keep it framed. Sketch the arc and sight lines from above ([01:07](https://youtu.be/cd_mL8ZcLu4?t=67)). | The pivot can stay centered while visible faces and overlaps change. A background landmark helps distinguish the orbit from a spinning subject. |

## Block the space

1. **Map the set.** Mark the subject path, contact frames from Direction, camera positions and aim at the start, middle and end. Place a stationary landmark at another depth. Hide the construction grid: can a viewer still tell what moved? The isolated cube at [01:44](https://youtu.be/cd_mL8ZcLu4?t=104) shows why context matters.
2. **Construct the key views.** For a level, front-facing box, draw the horizon at eye level and run receding edges toward one vanishing point. As the camera shifts left, the box moves right and can expose its left side ([00:20](https://youtu.be/cd_mL8ZcLu4?t=20)). For a corner view, extend each family of parallel horizontal edges toward its own point on the horizon. Check both faces, including the far edges ([00:44](https://youtu.be/cd_mL8ZcLu4?t=44)). With fixed orientation, lens and framing settings, translation preserves those vanishing points while changing overlaps and apparent distances.
3. **Build the move once.** In layered 2D, offset scenery from one shared travel curve, allow extra artwork beyond the crop, and redraw newly exposed faces. In Blender, place stationary scenery at real depths and move a perspective camera. For a simple orbit, parent an offset camera aimed at a pivot Empty to that Empty and rotate the Empty. Keep the scenery fixed to avoid doubling the motion. Orthographic translation gives equal screen displacement at every depth; animate layer offsets explicitly if parallax is wanted.

## Worked example: a courier steps onto a painted mark

At 24 fps, track right from frame 1 to 25 at constant speed. Hold the courier's torso at 40% of frame width. The leading foot should land at 45% on frame 25. The table gives horizontal positions measured from the left edge.

| Stationary landmark | Depth along view axis | Frame 1 | Frame 13 | Frame 25 |
|---|---:|---:|---:|---:|
| Near post | 3 m | 30% | 20% | 10% |
| Painted mark at courier depth | 6 m | 55% | 50% | 45% |
| Distant roof | 12 m | 80% | 77.5% | 75% |

For 2D, slide the three layers left by 20%, 10% and 5% of frame width. For Blender, move the camera and courier 0.6 m right with fixed aim direction, a 36 mm lens, 36 mm sensor width and horizontal sensor fit. Here the shift as a fraction of frame width is `−camera travel / depth`. Recalculate for other lenses or moves.

## Review at delivery speed

- Scrub each overlap and contact. A planted foot must travel on screen with its ground mark for the whole plant. If a fixed prop seems to jump or follow the camera, trace it back to the set plan and correct the first inconsistent frame ([02:36](https://youtu.be/cd_mL8ZcLu4?t=156)).
- Play without guides at delivery aspect ratio. Check that the reveal lands on cue, foreground passes leave the action legible, and the move ends with clear [screen direction for the next cut](camera-shots-and-continuity.md).
- For a plan, record `frame | camera position and aim | subject position in frame | landmark change | contact or reveal`. For a review, report the first failing frame, the correction and the playback result. Mark untested playback as unverified.
