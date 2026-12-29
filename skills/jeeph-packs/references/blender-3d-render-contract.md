# Blender 3D render contract

Use this contract for every visual result produced through Jeeph Packs. It applies to animation renders, reanimations, story visualizations, shot previews, character presentations, environment studies and final exports.

## Required scene

Build and render each shot from an editable Blender 3D scene with a camera, geometry, materials, lighting and a support surface where needed. Save the `.blend` beside the render or at the agreed delivery path.

Keep written material alongside its render. Use drawings and 2D motion studies for analysis. When an editable HTML timeline is requested, assemble the rendered Blender footage with any titles and audio after the lighting checks.

Keep the render contract visible in the delivery brief:

- frame rate, frame range, resolution and aspect ratio
- Blender version and render engine
- active camera and output path
- editable `.blend` path
- required audio or image sequence output
- the frame used for the lighting and environment proof

## Helium

Use **Helium Sunlight** for new shots when the brief leaves the look open. Match the golden light in the finished soup render: warm highlights, visible shafts in the air, readable shaded surfaces, and a soft glow around bright openings. Keep the subject, setting and framing specific to the brief. The requested look, reference match and existing art direction take priority. Preserve authored lighting and materials when continuing a project.

1. **Shape the surfaces.** Keep silhouettes simple. Round close edges with small bevels and smooth curved surfaces. Use Principled BSDF with distinct roughness: try 0.4–0.55 for matte characters or wood, 0.18 for glazed ceramic and 0.1 for polished metal with Metallic 1. Keep grain and bump subtle at camera distance.
2. **Light the new scene.** In Blender 5.2 start without the startup light. Apply [sunlight.py](../../jeeph-animation-packs-production/scripts/sunlight.py) once before adding other lights or a compositor. Place the light just behind and to one side of the action. Use an opening or branches to divide the beam. Adjust the direction to suit the set and keep the source fixed through camera moves.
3. **Check the camera render.** Use Rendered view with Scene Lights, Scene World and the camera compositor. Check [God rays](#god-rays), highlights and contact shadows from the delivery camera. Keep detail on the shaded side of the subject and the same exposure across cuts. Material Preview omits the camera lighting and finish.

### Apply the sunlight preset

Set `preset` to the installed `sunlight.py` path in a Blender build script:

```python
import bpy, runpy

sunlight = runpy.run_path(str(preset))
rig = sunlight["apply_render"](bpy.context.scene, origin=(0, 0, 0), scale=1, yaw=0, cutters=True)
sunlight["apply_preview"]()
```

- Place `origin` at the base of the action. `scale=1` fits the 32 cm soup bowl and a camera about 65 cm away. For a standing character about 1.6 m tall, start at `scale=5`. Scale changes light distances, power, haze density and volume range together. Check that the camera and action stay inside the haze through the move.
- `yaw` rotates the rig in degrees about Z. At zero the source sits toward −X and +Y with the camera on the −Y side. Set `cutters=False` when the set has its own window or shadow casters. The default dividers cast shadows without drawing a window in the render.
- The preset creates an editable **Helium • Sunlight** collection, a new World and a compositor. It uses a Sun, a focused Spot, two soft Area lights, a bounded volume, EEVEE at 64 samples, AgX Medium High Contrast, −0.92 EV and bloom. A second call returns the existing collection. Adjust the rig directly or rebuild from the clean scene to change parameters.
- For a requested engine such as Cycles, keep that engine and adapt the [lighting and volume](#god-rays) manually. For **soft Helium** or the old Material Preview look, use [helium.py](../../jeeph-animation-packs-production/scripts/helium.py) instead. It uses the packed `forest.exr`, diffuse daylight and −0.7 EV. For viewport-only work call the selected script's `apply_preview()` alone.

## Environment Shading and Finishing

Apply [Environment Shading and Finishing](../../jeeph-animation-packs-production/references/anime-environment-shading-and-finishing.md) to every shot, including simple studio setups. Start with the camera and an untextured blockout. Model the silhouettes, shadow casters, contact surfaces and near-camera geometry that must read at delivery size. Use materials for surface marks and image cards only for distant layers that remain stable through the camera move.

Keep one coherent lighting direction. Check the world, key light, shaded faces, contact shadows and highlights in the target renderer. Check repeated geometry, transparent cards, image-card edges, material scale and newly exposed set edges through the full camera move. Compare a clean render with the processed compositor result before delivery.

## God rays

Include [volumetric god rays](../../jeeph-animation-packs-production/references/anime-environment-shading-and-finishing.md#volumetric-god-rays) by default. Compare the same frame with **Morning haze** hidden from render and enabled, then leave it enabled. If the shafts wash out the action, reduce the Spot's volume contribution or the haze density. If the shot needs clear air, follow that direction. For transparent assets with rays, keep the clean layer and supply the lit composite or a separate synchronized atmosphere pass.

## Delivery checks

Before calling the visual result complete, verify:

- the image came from the active Blender camera
- the `.blend` reopens with the camera, lighting, materials and required textures intact
- the subject has readable contact shadows and a stable ground relationship
- Environment Shading and Finishing was applied
- when using rays, compare volume off and on at fixed exposure; check the beam follows its source and leaves the action clear
- any compositor bypass checks passed
- the first failing frame, if any, was corrected and checked again

Render the full agreed range and open the output to verify dimensions, timing and frame count. If rendering fails, report the blocker, files actually saved and any unfinished frames. Label test frames as proofs.
