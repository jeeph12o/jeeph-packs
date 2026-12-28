# Lenses and camera movement

Use when matching a reference view, changing focus, planning a tracking shot or keeping a subject the same size during a dolly zoom. Numbers follow [StudioBinder's The Shot List](https://www.youtube.com/playlist?list=PLEzQZpmbzckV0_a2QCO2qF9Yfe-LKSDha). The linked frames show visual cues. The Blender setups below are ways to produce them. A single frame cannot identify the exact lens, sensor or support.

## Match perspective, then framing

**07. Camera Lenses.** Compare the width of the store aisle at [06:31](https://youtu.be/uSsIqR3DuK8?t=391), the layered crowd at [10:15](https://youtu.be/uSsIqR3DuK8?t=615) and the tiny rounded forms at [11:27](https://youtu.be/uSsIqR3DuK8?t=687). The [lens guide](https://www.studiobinder.com/videos/camera-lens-guide/) distinguishes fixed and variable focal lengths from close-focus capability.

1. Put one marker at the face, another at the near hand and a third behind the subject. Move the camera until their relative sizes and overlaps match. A closer viewpoint enlarges the near hand relative to the face.
2. Set output aspect, sensor fit and sensor dimensions. Adjust focal length to fit the frame. Compare equivalent crops from the same position before changing camera distance again.
3. **27. Everyone Gets This Wrong About Cameras.** The sensor diagrams show 36 × 24 mm at [05:37](https://youtu.be/v0ciVh7ii-o?t=337) and 13.2 × 8.8 mm at [06:53](https://youtu.be/v0ciVh7ii-o?t=413). With horizontal fit, the same aspect and a rectilinear camera, preserve horizontal field of view with `new lens = old lens × new active width / old active width`. Example: 50 mm on 36 mm becomes about 18.33 mm on 13.2 mm. Recheck focus and blur separately.

## Pull focus on a cue

**04. Depth of Field Explained.** In the hospital corridor, sharp detail passes from a masked patient [08:58](https://youtu.be/ZGNUqNFfD8M?t=538) to another face [09:06](https://youtu.be/ZGNUqNFfD8M?t=546), then to the worker farther back [09:09](https://youtu.be/ZGNUqNFfD8M?t=549).

- Give each target an arrival frame and a readable hold. If both expressions must read together, test deeper focus first.
- In Blender, enable depth of field and use one focus Empty. Key it at the first subject's depth, carry it to the next plane on the gaze or reveal cue, then follow that subject through the hold. With a moving camera, check depth along its viewing axis at each key.
- Compare [focus on and off](../anime-environment-shading-and-finishing.md#lighting-focus-and-staging). If a passerby briefly takes focus, shorten the pull or adjust the crossing. If the viewer misses the receiving face, hold it sharp longer.

## Choose what stays steady

Use [Camera movement and depth](../camera-movement-and-depth.md) for path construction and parallax. Select a support by what should remain fixed during the move.

| Source evidence | Animation decision | Playback test |
|---|---|---|
| **05. Camera Gear.** Jib arm [07:35](https://youtu.be/heJ9hWNb10g?t=455), dolly rails [11:12](https://youtu.be/heJ9hWNb10g?t=672), body mount [14:25](https://youtu.be/heJ9hWNb10g?t=865). | For a jib, offset the camera from a pivot and swing the arm. For a dolly, constrain travel to the rail. For a body mount, hold the camera offset in torso space. | Inspect height and clearance along the arc, rail drift or frame movement relative to the chest. |
| **26. How Camera Rigs Shape the Way Movies Look.** Operator on stairs [05:55](https://youtu.be/EYnwOP3UHNg?t=355); handheld example [11:30](https://youtu.be/EYnwOP3UHNg?t=690). Captions discuss balance and fatigue. | Block the travel and aim first. For a stabilized follow, smooth the path across steps. For handheld, add small corrections where the operator catches up or stops. | Toggle the corrections off. Restore only those that preserve the face, horizon intent and contact. |
| **06. Camera Movement.** A lateral arrow [19:37](https://youtu.be/IiyBo-qLDeM?t=1177) precedes the terminal view [19:41](https://youtu.be/IiyBo-qLDeM?t=1181). The arc diagram [20:52](https://youtu.be/IiyBo-qLDeM?t=1252) circles the subject. | Truck to preserve a profile. Arc to reveal a hidden face or new side. Sketch which foreground edge will cross the subject. | Track one fixed background mark and the subject's silhouette. Check each reveal before the next cut. |

**19. Tracking Shot.** At the pool, a red jacket anchors the first table [14:10](https://youtu.be/6Kpr2MuKW0A?t=850), crosses toward another group [14:25](https://youtu.be/6Kpr2MuKW0A?t=865) and leaves the second pair to hold attention [14:30](https://youtu.be/6Kpr2MuKW0A?t=870). For a handoff, block both groups before animating the camera. Mark the first subject's departure, the frame both groups are identifiable and the new subject's first action. Ease the aim onto the new pair before that action. Check the transfer with dialogue muted.

## Dolly zoom: keep one plane fixed

**14. Ultimate Guide to the Dolly Zoom.** The diagram pairs a forward move with a wider lens at [01:33](https://youtu.be/9uwp-xksCAc?t=93). Compare the diner window and parked cars at [04:48](https://youtu.be/9uwp-xksCAc?t=288) and [04:55](https://youtu.be/9uwp-xksCAc?t=295) for the reverse pairing.

**Original Blender projection test.** Use 1920 × 1080, square pixels, 24 fps, perspective, horizontal fit and a 36 mm sensor width. Center a 1 m wide plane perpendicular to the view. Place an equal plane 4 m behind it. Measure their projected corners independently, since the near plane can hide the far one.

1. For frames 1 through 49, set `u = (frame - 1) / 48`, `s = u² × (3 - 2u)` and `d = 4 - 2s` metres. Move only along the view axis. The first and last samples are two seconds apart.
2. Set `lens_mm = 12 × d` at every sample. Refocus on the near plane if depth of field is enabled. On a moving subject, use current camera-space depth for `d`.
3. Check `width_px = 1920 × lens_mm × width_m / (36 × depth_m)`. Use `d` for the subject and `d + 4` for the background.

| Frame | Distance | Lens | Subject | Background |
|---:|---:|---:|---:|---:|
| 1 | 4 m | 48 mm | 640 px | 320 px |
| 25 | 3 m | 36 mm | 640 px | 274.29 px |
| 49 | 2 m | 24 mm | 640 px | 213.33 px |

Blender 5.2.1 LTS held the subject at 640 px across all 49 projected samples. This checks geometry. Review the finished shot separately for focus, clipping and whether the background shift lands on the character's realization. If subject width drifts mid-move, compare `lens_mm / d` frame by frame.
