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

Use **Helium** for new shots when the brief leaves the look open. Match the soft daylight in the Gemini Helium soup viewport example. Use the user's requested style, source match or existing art direction first. Preserve authored lighting and materials when continuing a project. A request for a specific engine, such as Cycles, overrides that setting only.

1. **Shape the surfaces.** Keep silhouettes simple. Round close edges with small bevels and smooth curved surfaces. Use Principled BSDF with distinct roughness: try 0.4–0.55 for matte characters or wood, 0.18 for glazed ceramic and 0.1 for polished metal with Metallic 1. Keep grain and bump subtle at camera distance.
2. **Light the new scene.** In Blender 5.2, run [helium.py](../../jeeph-animation-packs-production/scripts/helium.py) once on the new scene before adding shot-specific lights. Start without the startup point light. The script sets Material Preview, an EEVEE World with the packed `forest.exr`, soft contact shading and AgX. It replaces the active scene's World assignment, renderer and grade. It leaves objects, materials, cameras, frame settings and files alone. For a different engine or an existing scene, adapt the look manually.
3. **Check the camera render.** Compare a representative frame with Material Preview. Look for soft gradients on the subject, a narrow shadow where it touches the ground, visible detail on the dark side and controlled reflections. Keep the same exposure across a cut. If a room blocks the light, add a broad Area light at the window and recheck. Use the actual render for approval; Material Preview ignores scene lights and the scene World.

The preset uses Blender's bundled studio light at strength 1 and rotation 0, with Scene Lights and Scene World off in Material Preview. For camera renders, the environment lights and reflects in the scene while the camera sees a neutral backdrop. Start with EEVEE at 64 samples, AgX Medium High Contrast and exposure −0.7 EV. Adjust exposure for the shot. If the studio light is unavailable, report the substitution and use a neutral World with a large soft key and gentle fill.

From a Blender build script, set `preset` to the installed `helium.py` path and run `runpy.run_path(str(preset), run_name="__main__")` after importing `runpy`. For a viewport-only request, use `runpy.run_path(str(preset))["apply_preview"]()` to keep render settings unchanged.

## Environment Shading and Finishing

Apply [Environment Shading and Finishing](../../jeeph-animation-packs-production/references/anime-environment-shading-and-finishing.md) to every shot, including simple studio setups. Start with the camera and an untextured blockout. Model the silhouettes, shadow casters, contact surfaces and near-camera geometry that must read at delivery size. Use materials for surface marks and image cards only for distant layers that remain stable through the camera move.

Keep one coherent lighting direction. Check the world, key light, shaded faces, contact shadows and highlights in the target renderer. Check repeated geometry, transparent cards, image-card edges, material scale and newly exposed set edges through the full camera move. Compare a clean render with the processed compositor result before delivery.

## God rays

Keep the default air clear. When the brief, handoff or reference calls for [volumetric god rays](../../jeeph-animation-packs-production/references/anime-environment-shading-and-finishing.md#volumetric-god-rays), use the guide's light, occluder and volume setup. Check the effect from the delivery camera at the intended exposure. For transparent assets with rays, keep the clean layer and supply the lit composite or a separate synchronized atmosphere pass.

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
