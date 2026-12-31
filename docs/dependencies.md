# Dependencies by task

For planning, timing and acting advice, install the six Jeeph folders as described in the [README](../README.md#install). [OpenCode](https://opencode.ai/docs/skills/) discovers each skill by its folder name. Try `@jeeph-packs Plan a two-second reaction shot at 24 fps.` This needs no research tools or rendering software.

## Live Blender setup

1. Install [Blender](https://www.blender.org/download/). Follow [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) to install its add-on, configure the MCP server in your agent and connect the running Blender instance. Use a trusted local connection because the server can execute Python in your scene.
2. For technical skill routing, install [arjun988/blender-skills](https://github.com/arjun988/blender-skills) for your agent. Keep the shared references with the skills. Confirm your catalog lists `blender-director` and the specialists you need. Reuse your existing Blender MCP server.
3. Open the intended scene. Ask `@jeeph-packs` for a connection check. Confirm the reported scene, camera and frame range before editing. See the [live workflow](../skills/jeeph-packs/SKILL.md#blender-mcp-workflow) for tool calls and preview checks.

Planning from a brief works without either integration. If the connection fails, a saved file can support local background work. Reconnect for unsaved scene changes. Keep rendering local unless you approve a paid or cloud operation.

## Tools the pack uses on demand

| Task | Tool and setup | If unavailable |
| --- | --- | --- |
| Compare an unknown reference with published sources | `browser` comes with the [OpenCode desktop app](https://opencode.ai/download). Open the session there for access to the in-app browser. | Supply a source name, link or comparison images. Leave uncertain sources unfiled. |
| Inspect movement or identify a video reference | Install `watch` from [bradautomates/claude-video](https://github.com/bradautomates/claude-video) and follow its first-run setup. | Provide timestamped frames. Captions alone cannot verify visual details. |
| Open the optional [Jeeph model](../skills/jeeph-animation-packs-character-model/references/roblox/models.md), edit a rig or render a shot | Install the [Blender Foundation's Blender application](https://www.blender.org/download/). | Work from the brief or supplied previews. Report which edits or renders still need Blender. |
| Check animated subjects against the camera frame | Use `blender-camera-framing` from [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills). | Review available frames manually and flag any unchecked range or clipping. |
| Author or validate an editable HTML video | Follow [HeyGen's HyperFrames setup](https://github.com/heygen-com/hyperframes) for the `hyperframes` skill and CLI. | Prepare the media list, frame rate and edit cues. Leave composition and validation pending. |
| Extract and sync effects from local footage | Install the optional [`jeeph-sfx-extractor`](https://github.com/jeeph12o/jeeph-sfx-extractor) add-on. Requires Python 3.10+, NumPy, FFmpeg and FFprobe. | Mark sound cues manually or keep the extraction step pending. |

For local video inspection, `watch` uses [Python](https://www.python.org/downloads/) 3.10+, [FFmpeg](https://ffmpeg.org/download.html) for frame extraction and [yt-dlp](https://github.com/yt-dlp/yt-dlp) for supported URLs. Use `--engine local --no-whisper` by default. Get permission before uploading user files or using cloud processing.

## Optional skills you can request

For recent tutorials or discussions, try `@last30days Find recent Blender character animation tutorials.` The project is [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill). Jeeph Packs leaves this search to you. Check the original sources before relying on a technique.

All ten Blender skills below come from [EL4CTEO's Blender Skills collection](https://github.com/EL4CTEO/blender-skills). Jeeph Packs explicitly calls only the camera-framing skill. You can request the others by ID when useful.

| Skill | Use it for |
| --- | --- |
| `blender-core` | Check Blender setup, inspect a scene or run Blender Python. |
| `blender-hardsurface-modeling` | Build props and fix bevels or shading seams. |
| `blender-geometry-nodes` | Build procedural geometry or debug node connections. |
| `blender-pbr-materials` | Connect texture maps and tune surface materials. |
| `blender-character-rigging` | Fit skeletons, paint weights and test joint deformation. |
| `blender-animation` | Edit keyframes, retarget motion or check loops. |
| `blender-camera-framing` | Check subject bounds, safe areas and clipping across frames. |
| `blender-weather-fx` | Create skies, fog, precipitation or lightning. |
| `blender-rendering` | Configure previews, render passes and final output. |
| `blender-compositing` | Combine passes and adjust exposure or effects. |

## Installing external skills

Follow the linked project's setup instructions for its scripts, tools and any required accounts. For manual OpenCode installation, keep the complete skill folder, including supporting files, under `~/.config/opencode/skills/<skill-id>/` or the project's `.opencode/skills/<skill-id>/`. Verify `<skill-id>/SKILL.md` exists, then try `@<skill-id>` in OpenCode. Keep credentials outside the repository.

Jeeph Packs ships no external skills or applications. Each project has its own license and service terms. The pack's [MIT license](../LICENSE) covers original instructions and scripts; [Jeeph model terms](../LICENSE-JEEPH.md) cover the separate [Jeeph Model Pack](../README.md#model-packs).
