# Blender 3D render contract

Use this contract for every visual result produced through Jeeph Packs. It applies to animation renders, reanimations, story visualizations, shot previews, character presentations, environment studies and final exports.

For motion work, follow the [animation brief](../SKILL.md#ask-before-making-an-animation) before scene setup. Carry the agreed movement, art style and lighting through the preview and final render.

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

## Lighting and materials

Match the brief, reference and existing art direction. Preserve authored lighting and materials. For a new shot, choose light sources and surfaces that fit the setting and action. Check their appearance through the delivery camera in the target renderer.

Use [soft Helium](../../jeeph-animation-packs-production/scripts/helium.py) only when explicitly requested.

## Environment Shading and Finishing

Apply [Environment Shading and Finishing](../../jeeph-animation-packs-production/references/anime-environment-shading-and-finishing.md) to every shot, including simple studio setups. Start with the camera and an untextured blockout. Model the silhouettes, shadow casters, contact surfaces and near-camera geometry that must read at delivery size. Use materials for surface marks and image cards only for distant layers that remain stable through the camera move.

Keep one coherent lighting direction. Check the world, key light, shaded faces, contact shadows and highlights in the target renderer. Check repeated geometry, transparent cards, image-card edges, material scale and newly exposed set edges through the full camera move. Compare a clean render with the processed compositor result before delivery.

## God rays

Use [volumetric god rays](../../jeeph-animation-packs-production/references/anime-environment-shading-and-finishing.md#volumetric-god-rays) only when the brief, reference or existing scene calls for them. For transparent assets with rays, keep the clean layer and supply the lit composite or a separate synchronized atmosphere pass.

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
