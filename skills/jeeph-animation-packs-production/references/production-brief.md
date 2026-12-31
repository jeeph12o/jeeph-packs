# Production brief

Fill the fields that matter for the requested shot. Leave unknowns marked as assumptions rather than inventing project settings.
For shot selection, coverage and cuts, use [Camera shots and continuity](camera-shots-and-continuity.md). For moving shots, use [Camera movement and depth](camera-movement-and-depth.md). If an editable HTML-timeline video is requested, use the `hyperframes` skill for composition authoring and validation.
For repeated geometry, grass, anime materials and UVs, image cards, lighting, focus, or compositing, use [Anime environment shading and finishing](anime-environment-shading-and-finishing.md).

## Delivery

For a visual deliverable, follow the [Blender 3D render contract](../../jeeph-packs/references/blender-3d-render-contract.md). Record the lighting comparison at the same exposure and camera position.

| Field | Value |
|---|---|
| Animation style / timing and movement | |
| Art style / palette and mood | |
| Lighting / time of day | |
| Reference details to match / choices delegated to the team | |
| Blender version / renderer | |
| FPS / frame range | |
| Resolution / aspect ratio | |
| Editable `.blend` / render path | |
| Active camera / lighting proof frame | |
| Lighting and materials / camera render / contact shadows | |
| If using volumetric rays: volume off and on / highlights | |
| Scene reopened / output dimensions, timing and frame count verified | |
| Audio or synchronization needs | |

## Shared timing

Use the [animation core](../../jeeph-packs/references/animation-core.md#coordinate-the-shot) and Direction's existing beat times. Add relevant columns to the current cue sheet. Record the effective frame rate, first frame and audio time at that frame. Label proposed cues and keep a silent brief silent.

At normal speed, `cue seconds = audio seconds at first frame + (cue frame - first frame) / effective fps`. If frame 101 lines up with 2.00 seconds in the recording at 24 fps, frame 113 lands at 2.50 seconds. Round only when mapping to the destination frame or sample.

| Frame or time | Pose, support and target | Angle, move or cut | Visible change | Sound or silence | Playback check |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

For [Blender motion](../../jeeph-packs/references/blender/animation.md#check-curves-and-playback), mark first touch, load, last held frame, release and reaction as needed. Record the support, the contact point and any control switch. For a loop, distinguish the last displayed frame from the closing key and note the travel per repeat. Check the contact in a fixed view, then through the actual camera move or cut.

For a recorded cue, note the file, in-file anchor, audible onset if known and tail. After retiming, check the affected cut, contact, response and audio together. Check overlap, fades and levels against the delivery requirements.

## HyperFrames handoff (when requested)

| Field | Value |
|---|---|
| HyperFrames project path | |
| Blender media paths under the project | |
| Source FPS, frame range, and clip trims | |
| Resolution and aspect ratio | |
| Required cut, title, overlay, and effect cues | |

## Shot

For an anime background or a set built from an image, use [Anime environment blockout](anime-environment-blockout.md).

| Field | Value |
|---|---|
| Shot purpose | |
| Shot size, camera side, projection and lens | |
| Hold or move; camera path, aim and cue frames | |
| Subject position in frame; near/far landmarks and expected displacement or reveal | |
| Cut range, subjects, contacts, and screen direction | |
| Playback check at contact or reveal; result | |
| Environment, props and known scale reference | |
| Reference crop and landmarks used to align the camera | |
| Set contact heights, clearances and any unverified contacts | |
| [Jiggle physics](../../jeeph-animation-packs-character-model/references/floppy-jiggle-rig.md#tune-and-verify): driver, proxies, spring settings, stop / peak / settle frames, cache range and bake status, render check | |
| Repeats: dimensions, offsets, end coverage; scatter mask and path clearance | |
| Materials, textures, UVs and shared assignments | |
| Image cards: source, orientation, alpha, light response and visibility | |
| Lighting and atmosphere: world, key, fill and practicals | |
| Focus target, depth of field and readable subjects through the range | |
| Color management, compositor effects and bypass comparison | |
| Paint-over: still only or tracked; frames checked for flicker or drift | |
| First failing frame, correction and recheck result | |

## Ability or power system

| Field | Value |
|---|---|
| Ability and visual identity | |
| Trigger and wind-up | |
| Origin, target, range, and travel | |
| Contact, area, duration, and end state | |
| Cost, limits, failure, or counterplay | |
| Performance cue frames / times | |
| Required visual and sound cues | |

Keep mechanics legible through cause and effect. The direction plan owns the character's performance timing; this brief records the system behavior and production cues that must line up with it.
