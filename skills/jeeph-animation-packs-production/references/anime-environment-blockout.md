# Anime environment blockout in Blender

Use the camera to decide which shapes need geometry. Mix 3D's [Blender Anime Style Course For Free, episode 1](https://youtu.be/lStbd7iKHH4) builds a bus shelter through the untextured roof stage. The timestamps show the modeling steps. The contact example and review checks below apply them to animation.

For roof tiles, street furniture, materials, image cards, lighting and compositing after blockout, continue to [Anime environment shading and finishing](anime-environment-shading-and-finishing.md).

## Match the view before detailing

1. **Keep three views open.** Use a modeling viewport, a clean camera view with Passepartout at full opacity, and the reference in an Image Editor ([02:12](https://youtu.be/lStbd7iKHH4?t=132), [03:04](https://youtu.be/lStbd7iKHH4?t=184)). Set the delivery aspect first. The example uses 1280 × 720 ([04:45](https://youtu.be/lStbd7iKHH4?t=285)). For portrait delivery, choose a new crop around the action and mark what must remain visible.
2. **Start with the longest ground edge.** Stretch a plane into the road. Add a raised sidewalk from a box, bevel the curb edge and extend the walking surface ([05:37](https://youtu.be/lStbd7iKHH4?t=337), [08:09](https://youtu.be/lStbd7iKHH4?t=489), [09:37](https://youtu.be/lStbd7iKHH4?t=577)). Check both ends of the curb against the frame edges and add a temporary upright at a known height.
3. **Separate camera errors from placement errors.** If the curb slope, post spacing and roofline all disagree with the intended view, revisit camera position, aim and framing. If only one prop misses, adjust that prop. Confirm the ground level in an orthographic view ([11:44](https://youtu.be/lStbd7iKHH4?t=704)). Save this layout before adding detail.

The instructor uses a patched Blender 3.0.1 build ([01:34](https://youtu.be/lStbd7iKHH4?t=94), [05:05](https://youtu.be/lStbd7iKHH4?t=305)). Stock Blender 5.2 supports the geometry below in Solid view. Leave the project's renderer and add-ons intact for this pass.

## Build one editable part before repeating it

| Part | Construction | Check in the shot |
|---|---|---|
| Bin on a post ([13:08](https://youtu.be/lStbd7iKHH4?t=788), [14:24](https://youtu.be/lStbd7iKHH4?t=864), [16:03](https://youtu.be/lStbd7iKHH4?t=963)) | Snap the 3D cursor to the post top and place the bin there. Taper the body, extrude the lip, inset the sloped face and delete its center. Use Solidify for rim depth. | The opening reads at delivery size and the post meets the pavement. |
| Tubular bench ([16:41](https://youtu.be/lStbd7iKHH4?t=1001), [18:15](https://youtu.be/lStbd7iKHH4?t=1095), [19:28](https://youtu.be/lStbd7iKHH4?t=1168)) | Draw half the bent rail as a curve path. End on the mirror plane with a flat tangent across the join. Mirror, give the curve a round bevel and stand it upright. Use `Alt+D` for parallel rails that should share edits. | Look for a kink at the center, floating legs or a gap under the seated figure. |
| Footings and gables ([20:15](https://youtu.be/lStbd7iKHH4?t=1215), [23:57](https://youtu.be/lStbd7iKHH4?t=1437), [26:41](https://youtu.be/lStbd7iKHH4?t=1601)) | Place the bases in plan view. Build one end frame flat. Mirror the rafters and braces about the crossbeam center, then stand the frame up. Parent the parts to a common root and duplicate the complete assembly. | Move the duplicate. Its braces should follow its own center, and each post should land on a footing. |
| Roof ([28:06](https://youtu.be/lStbd7iKHH4?t=1686), [29:16](https://youtu.be/lStbd7iKHH4?t=1756), [30:14](https://youtu.be/lStbd7iKHH4?t=1814)) | Fit one plane to the rafter pitch in side view, extend it past the eaves and duplicate it for the opposite slope. Add Solidify for thickness. | Inspect the ridge from both ends for a gap or intersecting faces. Resolve the seam before adding tiles. |

**Reuse rules.** A [linked duplicate](https://docs.blender.org/manual/en/5.2/scene_layout/object/editing/duplicate_linked.html) shares mesh or curve data while retaining its own transform. Make the data single-user before changing just one shape. If symmetry breaks, check the [Mirror Object](https://docs.blender.org/manual/en/5.2/modeling/modifiers/generate/mirror.html) and its local axes. `Ctrl+L` → [Copy Modifiers](https://docs.blender.org/manual/en/5.2/scene_layout/object/editing/link_transfer/link_data.html) replaces the receiving stacks with a copy of the active object's stack. Check existing modifiers first.

## Worked check: keep a seat at the agreed height

Assume a level pavement, unit object scale, a horizontal round rail and curve point radii of 1. For a seat surface **450 mm** above the pavement, set the path centerline to **425 mm** with a **25 mm** bevel depth. Increasing the bevel to **35 mm** raises both linked seat surfaces to **460 mm**. Lower just the upper control points to **415 mm**. Verify that both rail tops return to **450 mm** and all feet remain at **0 mm**.

## Review before shading

- Preview the untextured set at delivery size. Check the character's silhouette between supports and the seat, hand and foot contacts on the frames specified by Direction. Use a scale proxy if the asset is unavailable and mark character contact as unverified.
- For a [moving camera](camera-movement-and-depth.md), scrub the whole move for occlusion, exposed set edges and shifting ground contacts. Record the first failing frame and the result after correction in the [production brief](production-brief.md).
