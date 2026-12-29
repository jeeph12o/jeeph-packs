# Anime environment shading and finishing

Start with the [camera and untextured set](anime-environment-blockout.md). Check the shot at delivery size and identify which details need a silhouette, cast shadow or physical contact. Model those. Use materials for surface markings and image cards for distant layers that hold up through the camera move.

Timestamps point to [Mix 3D's anime course](https://www.youtube.com/playlist?list=PLMw2Rrc3I2CxHPR500sjaDaJftYYrp42H). The workflows below adapt its Blender 3.0.1 shelter still to Blender 5.2. The measured examples use test dimensions; fit each set to its own scale and action.

## Repeat geometry without losing alignment

For fixed spacing, use [Array](https://docs.blender.org/manual/en/5.2/modeling/modifiers/generate/array.html) with **Shape: Line**, **Offset Method: Offset** and a **Translation** vector. Use **Relative** when spacing should follow the source bounding box. On [Array (Legacy)](https://docs.blender.org/manual/en/5.2/modeling/modifiers/generate/array_legacy.html) (`ARRAY` in Python), enable Constant Offset and disable Relative Offset for the same fixed spacing. Check object scale and local axes first.

| Detail | Build and check |
|---|---|
| Tiles ([ep. 2, 01:20](https://youtu.be/dEX1UnlbK_I?t=80), [05:20](https://youtu.be/dEX1UnlbK_I?t=320)) and ridge ([15:20](https://youtu.be/dEX1UnlbK_I?t=920)) | Shape one curved profile. Check Face Orientation, set Solidify inward, array along the eave and up the slope, then align to the rafters. Fit a half-cylinder ridge cap. Inspect both ends and separate overlapping faces that flicker. |
| Stairs ([ep. 2, 22:40](https://youtu.be/dEX1UnlbK_I?t=1360), [42:00](https://youtu.be/dEX1UnlbK_I?t=2520)) | Measure ground and landing elevations. With local Y forward and Z up, offset the tread by `(0, run, rise)`. Verify first and last front edges and check feet against every used step on Direction's contact frames. |
| Street furniture ([ep. 2, 22:20](https://youtu.be/dEX1UnlbK_I?t=1340), [27:00](https://youtu.be/dEX1UnlbK_I?t=1620), [49:00](https://youtu.be/dEX1UnlbK_I?t=2940)) | Leave room for a light inside the housing. Keep a live bevel on close metalwork and resolve short edges that cause pinching. Decimate only a separate static copy; compare its silhouette at the closest view. |
| Small details ([ep. 3.1, 00:58](https://youtu.be/Pvo8m3S7uaU?t=58), [12:32](https://youtu.be/Pvo8m3S7uaU?t=752)) | Link repeated caps and fittings. Inset and extrude curb recesses only where the relief reads. Keep the walking surface clear and check for intersecting bevels. |

**Worked spacing checks** (unit scale, meters). An array of `N` parts spans `part length + (N − 1) × spacing`. The first part already counts.

- **Roof:** a 0.30 × 0.40 tile, 12 across at 0.30 and 6 rows at 0.32, gives 72 tiles covering 3.60 along the eave and 2.00 up the slope. At a 25° pitch, check the 2.00 in the roof's local frame. Each row overlaps by 0.08.
- **Stairs:** place the first tread front at Y = 0, Z = 0.16. Eight treads with translation `(0, 0.28, 0.16)` put the last front at Y = 1.96, Z = 1.28. Check the back edge separately against the landing.

## Keep grass off the path

The [hair-particle example, ep. 2, 52:20–54:20](https://youtu.be/dEX1UnlbK_I?t=3140) slows down as the count increases. Hand-place a few foreground tufts or use this Geometry Nodes setup for larger areas:

1. Split off the path faces. Set a Boolean face attribute `verge` on the planting strips only. Feed **Named Attribute** into **Distribute Points on Faces → Selection**. Leave a margin for the tuft width.
2. Connect Points and Rotation to **Instance on Points**. Feed **Collection Info** with Separate Children and Reset Children into Instance; enable Pick Instance. Put each tuft's origin at its base. Join the instances with the ground mesh.
3. Use a fixed seed and modest density. Compare the same planting area at the start, middle and end of the move. Check the full tuft width against the path and curb. Realize a small sample for geometry checks; keep the shot instanced unless export requires a mesh.

## Materials and image cards

- **Road and metal** ([ep. 3.1, 07:58](https://youtu.be/Pvo8m3S7uaU?t=478), [16:59](https://youtu.be/Pvo8m3S7uaU?t=1019)). Correct stretched UVs before adjusting texture scale. Use the source color space for artwork and Non-Color for separate roughness, height and normal maps. Link materials only where edits should propagate. Check scale and orientation on each receiving object.
- **Ground and roof** ([ep. 3.2, 01:20](https://youtu.be/mmLtg2yHVNE?t=80), [03:40](https://youtu.be/mmLtg2yHVNE?t=220)). Use Object or Generated coordinates → Noise Texture → Color Ramp for broad shifts within the palette. Control roughness with its own ramp. For shallow texture, feed height into Bump and its Normal into Principled BSDF. Reduce detail if highlights crawl during playback.
- **Edges and corners** ([ep. 3.2, 05:00](https://youtu.be/mmLtg2yHVNE?t=300)). Blender 5.2 EEVEE can use the Ambient Occlusion shader node, but [Only Local is unsupported](https://docs.blender.org/manual/en/5.2/render/eevee/limitations/nodes_support.html). A 5.2.1 render produced contact darkening; toggling Only Local made no pixel difference. [Fast GI Approximation](https://docs.blender.org/manual/en/5.2/render/eevee/render_settings/raytracing.html) has a separate Ambient Occlusion method. Check for double darkening. Use geometry or the Bevel modifier for rounded edges in EEVEE. The [Bevel shader node](https://docs.blender.org/manual/en/5.2/render/shader_nodes/input/bevel.html) is Cycles-only.
- **Two-tone bin** ([ep. 3.1, 23:19](https://youtu.be/Pvo8m3S7uaU?t=1399)). Feed Generated → Mapping → linear Gradient Texture → Color Ramp. Rotate the gradient to run up the bin. Set interpolation to Constant for a sharp paint boundary, then move the stop to set its height.

### Choose what the image alpha controls

| Use | Wiring and camera check |
|---|---|
| Bin icon ([ep. 3.1, 25:46](https://youtu.be/Pvo8m3S7uaU?t=1546)), lettering ([ep. 3.2, 10:20](https://youtu.be/mmLtg2yHVNE?t=620)) or road marking ([26:40](https://youtu.be/mmLtg2yHVNE?t=1600)) | Rotate and fit the target UV island. For a single mark, set Image Texture extension to Clip and move unrelated islands outside the graphic. Mix Color: A = surface, B = ink, Factor = image alpha. Feed Result to Base Color and leave Principled Alpha at 1. The marking should appear once on a solid surface. |
| Sky ([ep. 3.2, 15:20](https://youtu.be/mmLtg2yHVNE?t=920)) or tree ([19:00](https://youtu.be/mmLtg2yHVNE?t=1140)) | Use Blender 5.2's built-in [Add → Image → Mesh Plane](https://docs.blender.org/manual/en/5.2/modeling/meshes/import_images_as_planes.html). For a cutout, check Image Alpha → Principled Alpha and the EEVEE Dithered render method. Test edges against light and dark backgrounds. For an unlit sky, use emission and check exposure. |

Inspect the plane's orientation, cast shadows and frame coverage through the [camera move](camera-movement-and-depth.md). Trim unused faces. Model the nearest trunk or branch if the move exposes the card edge or needs parallax within the tree.

## Lighting, focus and staging

1. **World and key** ([ep. 3.1, 06:31](https://youtu.be/Pvo8m3S7uaU?t=391), [ep. 3.2, 20:00](https://youtu.be/mmLtg2yHVNE?t=1200)). Rotate the World Environment Texture with Mapping around Z so the brightest direction agrees with the key. EEVEE (`BLENDER_EEVEE`) stores world lighting in an internal probe. Check [World Settings → Sun](https://docs.blender.org/manual/en/5.2/render/eevee/world_settings.html) for an extracted sun before adding a Sun or Area light. Verify one coherent shadow direction, readable shaded faces and unclipped highlights.
2. **Practical lights** ([ep. 3.2, 18:00](https://youtu.be/mmLtg2yHVNE?t=1080)). Use emission for the visible lamp and a small point light for its spill on nearby surfaces. Inspect shadows and sampling in the target renderer; the course uses older shadow controls.
3. **Focus** ([ep. 3.2, 24:00](https://youtu.be/mmLtg2yHVNE?t=1440)). Set the camera's focus object on the intended subject plane. Compare depth of field on and off at the nearest and farthest subject positions and at each reveal. Raise the f-stop or adjust focus if required faces, contacts or lettering blur.

## Volumetric god rays

1. Choose a source that belongs in the shot: sunlight through shutters, a streetlamp behind branches or a stage light through a gap. Aim a shadow-casting Sun or Spot through the opening. Keep its direction consistent with the lit surfaces and cast shadows. The source can be just outside the crop.
2. Enclose the beam path in a mesh with a volume material. Connect **Principled Volume → Material Output → Volume** and leave Surface empty. Begin with low density at scene scale. Adjust density, anisotropy, light power and the camera angle until separate shafts read against the background. Keep the volume boundary out of view. Use a darker background or reduce fill before adding more haze.
3. Render with Cycles or EEVEE. In EEVEE check volumetric shadows and volume sampling. Adjust softness and sampling until the occluder shapes the beam and contact shadows still anchor the subject. Use bloom only to finish highlights.
4. Compare the same camera frame with the volume off and on at fixed exposure. Restore the volume. Check that the shafts follow the opening, faces and action stay legible, and the beam ends naturally on the set. Inspect adjacent frames around movement and cuts for noise, flicker or sliding light.

## Compositing and paint-over

1. **Keep a bypass** ([ep. 3.2, 25:40](https://youtu.be/mmLtg2yHVNE?t=1540)). In Blender 5.2, `scene.compositing_node_group` holds the compositor. A tested path is Render Layers → [Lens Distortion](https://docs.blender.org/manual/en/5.2/compositing/types/transform/lens_distortion.html) → [Glare](https://docs.blender.org/manual/en/5.2/compositing/types/filter/glare.html) in Bloom mode → Group Output (Image). Compare the same frame with `scene.render.use_compositing` off and on, then restore the intended setting.
2. **Adjust one effect at a time.** Start at zero. Distortion bends straight lines; Dispersion separates color channels. Check rooflines, frame corners and lettering at delivery size. Raise the glare threshold if bloom washes out the sign or obscures a face.
3. **For a still**, keep the clean render. Try a low-opacity dry-brush layer ([ep. 3.2, 30:00–33:17](https://youtu.be/mmLtg2yHVNE?t=1800)). Paint highlights on light-facing edges and shadows on separate layers ([finale, 00:00](https://youtu.be/tXQLhpuYiL0), [07:20](https://youtu.be/tXQLhpuYiL0?t=440)). Keep optional [lens flare, 08:20](https://youtu.be/tXQLhpuYiL0?t=500) and [grading, 10:20](https://youtu.be/tXQLhpuYiL0?t=620) editable. The [promotional preview, 00:23](https://youtu.be/iYoDA2dzfD0?t=23) shows the finished shelter.
4. **For animation**, attach painted details to surfaces with UVs or track them through the shot. Keep lens effects in the compositor. Review consecutive frames for sliding highlights, unstable edges and changes in exposure. Treat single-frame paint-over as still-only until the full sequence passes.

## Check in Blender 5.2 before delivery

- Verify repeated geometry's local axes, transforms, evaluated count, end coverage and contact with its supporting structure.
- Verify every curb, tread, post and lamp base against the measured ground elevation. Scrub the full camera move for newly exposed set edges and intersections.
- Render representative camera frames with the final renderer, lighting, color management and compositor. Compare processed and bypassed output at delivery size.
- Confirm opaque materials remain opaque, transparent cards retain clean edges, and important markings face the intended camera.
- Inspect instances and material assignments after save and reopen. Keep texture paths packed or relative and check them on the delivery machine.
- Play the whole move for shadow, reflection, grain, glare and paint-layer flicker. Record the first failing frame, correction and recheck in the [production brief](production-brief.md).
