![Jeeph Packs — Jeeph and The Second Coming high-five. Animation principles inspired by Alan Becker.](docs/jeeph-packs-banner.png)

<p align="center"><strong>Eating soup in first person · OpenCode with GPT-6.3 Astra</strong></p>

<p align="center">
  <a href="https://raw.githubusercontent.com/jeeph12o/jeeph-packs/main/docs/opencode-soup-pov.mp4">
    <img src="docs/opencode-soup-pov.webp" width="640" alt="A green stick figure scoops up steaming soup and takes a sip as sunlight streams through the window.">
  </a><br>
  <a href="https://raw.githubusercontent.com/jeeph12o/jeeph-packs/main/docs/opencode-soup-pov.mp4"><strong>Watch with sound (MP4, 5 seconds)</strong></a> · Blender 5.2 · Helium Sunlight
</p>

| Antigravity | Claude Browser |
| :---: | :---: |
| Gemini Helium · High effort · Free version | Claude Sonnet 5.6 · Medium effort · Free version |
| ![Jeeph Packs: render a 5sec animation 2nd home coming seating on a chair eating on a soup in 1st person perspective](docs/soup-prompt.png) | ![/jeeph-packs render an 5 sec animation, green stick figure seating eating a soup at 1st person perspective](docs/claude-soup-prompt.png) |
| [![Gemini Helium final Blender render: The Second Coming lifts a spoonful of soup in golden window light.](docs/gemini-soup-render.webp)](https://raw.githubusercontent.com/jeeph12o/jeeph-packs/main/docs/gemini-soup-render.mp4) | [![A green stick figure scoops up soup and looks toward the window as the spoon rises.](docs/claude-soup-pov.webp)](https://raw.githubusercontent.com/jeeph12o/jeeph-packs/main/docs/claude-soup-pov.mp4) |
| [**Full Blender render (MP4, 5 seconds)**](https://raw.githubusercontent.com/jeeph12o/jeeph-packs/main/docs/gemini-soup-render.mp4) · [Viewport recording](https://raw.githubusercontent.com/jeeph12o/jeeph-packs/main/docs/soup-pov.mp4) | [Animation clip (MP4)](https://raw.githubusercontent.com/jeeph12o/jeeph-packs/main/docs/claude-soup-pov.mp4) |

I was trying out Gemini Helium and didn’t expect the animation to turn out this well, so I rushed the prompt. That’s why the spelling and grammar are a little off. I even typed “2nd home coming” instead of “The Second Coming.”

<p align="center">
  <strong><a href="https://github.com/jeeph12o/jeeph-packs/releases/download/v1.9.6/jeeph-packs-v1.9.6.zip">Download core skills v1.9.6</a></strong>
  &nbsp; · &nbsp; <a href="#blender-rendering">Rendering</a>
  &nbsp; · &nbsp; <a href="#animation-core">Animation core</a>
  &nbsp; · &nbsp; <a href="#model-packs">Model packs</a>
  &nbsp; · &nbsp; <a href="#train-from-a-reference">Training</a>
  &nbsp; · &nbsp; <a href="#install">Install</a>
  &nbsp; · &nbsp; <a href="#skills">Skills</a>
  &nbsp; · &nbsp; <a href="#optional-add-on">Add-on</a>
  &nbsp; · &nbsp; <a href="#story-and-voice">Story and voice</a>
  &nbsp; · &nbsp; <a href="docs/dependencies.md">Dependencies</a>
</p>

[![Follow @jeeph50 on TikTok](https://img.shields.io/badge/TikTok-%40jeeph50-000000?logo=tiktok&logoColor=white)](https://www.tiktok.com/@jeeph50)

# From Rig to Final Frame: 3D Animation in Blender

**Jeeph Packs** is a collection of six [OpenCode](https://opencode.ai/) skills focused on 3D character animation in Blender. Use your own characters or choose a [model pack](#model-packs). Describe a scene and ask for key poses, timing in frames, rig checks or a camera and lighting plan.

## Blender MCP

Jeeph Packs coordinates Direction, Character Model and Production. It connects directly to Blender through [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) to inspect the scene, make changes and review key frames.

Install the MCP server and Blender add-on separately. See [setup and connection check](docs/dependencies.md#live-blender-setup). To test the connection without editing your scene, try:

```text
@jeeph-packs Check Blender MCP and report the active camera and frame range. Do not edit the scene.
```

## Blender rendering

Before animating, Jeeph Packs [checks the brief](skills/jeeph-packs/SKILL.md#ask-before-making-an-animation) for movement, art style and lighting. It asks about missing choices together. You can also leave those choices to the team. For example: “Use snappy movement and flat colors. Choose the lighting for me.”

Choose [lighting and materials](skills/jeeph-packs/references/blender-3d-render-contract.md#lighting-and-materials) to suit the shot. Jeeph Packs preserves the lighting and materials in existing scenes. Use volumetric rays when the scene calls for them. Ask for [soft Helium](docs/helium.jpg) if you want diffuse daylight.

The [sunlit soup example](docs/helium-sunlight.jpg) shows the earlier Helium Sunlight preset. When upgrading from an older release, remove `jeeph-animation-packs-production/scripts/sunlight.py` if you copied that preset into your skills folder and have no local edits to keep.

Planning, notes and audio-only work can run without Blender. For [sound training](skills/jeeph-packs-train/references/training-rounds.md#sound-effects-and-sync), choose timing notes, WAV cuts or both. The [SFX extractor](#optional-add-on) is a separate install for measured cues and audio cuts.

## Animation core

Start with `@jeeph-packs` or call Direction, Character Model or Production directly. All four use the same [animation core](skills/jeeph-packs/references/animation-core.md) and keep your chosen design, rig, style and sound requirements.

1. **[The 12 principles of animation](skills/jeeph-animation-packs-direction/references/12-principles.md).** Plan the poses and timing first. Each principle has a practical test you can repeat from the same camera.
2. **[Blender animation](skills/jeeph-packs/references/blender/animation.md).** Check the poses in Blender, keep a grip on a moving handle, solve foot slide and review the loop at playback speed. If a pose fails even while held, see [rigging and hands](skills/jeeph-animation-packs-character-model/references/blender/rigging-and-hands.md).

The [rolling spool example](skills/jeeph-packs/references/animation-core.md#example-catch-a-rolling-spool) shows how a single contact frame guides a hand pose, camera angle and sound cue. The [production brief](skills/jeeph-animation-packs-production/references/production-brief.md#shared-timing) keeps those decisions on the same timeline.

For a drum solo, use [Drumming and stick control](skills/jeeph-animation-packs-direction/references/drumming.md) to time the release, catch and return to the snare. For a group dance, the [short Renegade guide](skills/jeeph-animation-packs-direction/references/renegade/short-version.md) shows how to keep the wrist cross and palm push readable on simple figures.

## Creative direction

Ask for the [Alan Becker study](skills/jeeph-animation-packs-direction/references/alan-becker/study.md) or name Alan Becker or Studio 3D as a reference to include those lessons.

The [14-episode study notes](skills/jeeph-animation-packs-direction/references/alan-becker/study.md#return-to-an-earlier-action) show how to match a repeated action across edits with different frame rates. The [performance guide](skills/jeeph-animation-packs-direction/references/alan-becker/performance.md) covers recovery and group reactions. The [rig guide](skills/jeeph-animation-packs-character-model/references/alan-becker/support-and-reach.md#two-hands-and-two-feet-under-load) checks both hands and feet under load. The [sound suggestions](skills/jeeph-animation-packs-production/references/alan-becker/scene-and-sound.md#sound-proposals-from-the-14-episodes) use visual cues from silent study copies.

## Model packs

The [core ZIP](https://github.com/jeeph12o/jeeph-packs/releases/download/v1.9.6/jeeph-packs-v1.9.6.zip) contains all six skills and no character files. You can skip model downloads entirely, or download a model on its own for Blender.

| Optional download | Contents | Credits and terms |
| --- | --- | --- |
| [Jeeph Model Pack v1.0.0](https://github.com/jeeph12o/jeeph-packs/releases/download/v1.5.0/jeeph-model-pack-v1.0.0.zip) | Editable `Jeeph.blend` character and rig | [Jeeph model terms](LICENSE-JEEPH.md) |

**Jeeph:** Extract the Jeeph Model Pack and open `Jeeph.blend` in Blender. To use the rig with OpenCode, give it the file path or follow the [model installation guide](skills/jeeph-animation-packs-character-model/references/roblox/models.md). If you already have Jeeph from v1.4.0, keep your copy. The model is unchanged.

The [offline SFX add-on](#optional-add-on) is a separate download.

**New in v1.2.0:** Block a [rope swing](skills/jeeph-animation-packs-direction/references/animezang/rope-swing.md), give [two characters different walks at the same pace](skills/jeeph-animation-packs-direction/references/jujutsu-kaisen/paired-walk.md), or plan a [tracking shot](skills/jeeph-animation-packs-production/references/studiobinder/lenses-and-camera-movement.md). When you ask to reanimate a clip, Jeeph Packs flags unfamiliar techniques by timestamp. Choose **Learn first** to study them with the trainer or **Continue with limits** to keep working with the existing guides.

## Try a shot

Paste this prompt into OpenCode after installation:

```text
@jeeph-packs Plan a two-second shot at 24 fps. Jeeph hears a noise,
freezes, then turns to look. Give me the key poses, frame numbers
and a camera angle that keeps the eyes visible.
```

One way to time those 48 frames:

| Frames | Performance | Camera |
| :--- | :--- | :--- |
| **01–08** | Jeeph hears the noise. The eyes move first. | Start in a three-quarter close-up. |
| **09–20** | Hold the shoulders still and let the smile fade. | Hold the frame so the change reads. |
| **21–36** | Turn the head, then let the shoulders follow. | Leave space in the direction of the turn. |
| **37–48** | Settle into the new pose with a small blink. | Stay on the reaction before cutting away. |

## Install

1. Download and extract the [v1.9.6 core ZIP](https://github.com/jeeph12o/jeeph-packs/releases/download/v1.9.6/jeeph-packs-v1.9.6.zip), or use the [six skill folders](skills/) from the source checkout. Character models are optional.
2. Copy all six folders **inside** [`skills/`](skills/) to one of the locations below. If upgrading, back up your lessons and any `assets/` folders, then merge local edits before replacing files.
3. In OpenCode, type `@jeeph-packs` followed by your shot brief. If the skills do not appear, use `/reload`.

| Install for | Destination |
| --- | --- |
| One project | `.opencode/skills/` in the project root |
| All projects on Windows | `%USERPROFILE%\.config\opencode\skills\` |
| All projects on macOS or Linux | `~/.config/opencode/skills/` |

## Skills

Start with `@jeeph-packs` for a complete shot, or call a specialist directly.

| OpenCode skill | When to use it |
| --- | --- |
| [`@jeeph-packs`](skills/jeeph-packs/SKILL.md) | Apply the animation core across a shot or organize references by source. |
| [`@jeeph-packs-train`](skills/jeeph-packs-train/SKILL.md) | Study a reference and save a reusable lesson in the relevant skill. |
| [`@jeeph-animation-packs-character-model`](skills/jeeph-animation-packs-character-model/SKILL.md) | Build a character, set up facial controls and check silhouette, support, reach and deformation. |
| [`@jeeph-animation-packs-direction`](skills/jeeph-animation-packs-direction/SKILL.md) | Block poses, time dialogue, stage groups and choreograph movement and reactions. |
| [`@jeeph-animation-packs-production`](skills/jeeph-animation-packs-production/SKILL.md) | Choose camera angles and cuts, plan lights and visual effects, sync and mix sound, and deliver renders. |
| [`@jeeph-packs-animation`](skills/jeeph-packs-animation/SKILL.md) | Run older prompts through Animation Direction. |

**External tools.** The controller loads research tools on demand. Training sessions check the tools needed to verify references. See the [dependency guide](docs/dependencies.md) for production tools.

## Train from a reference

Attach a clip you own and start a session explicitly:

```text
@jeeph-packs-train Study my clip from 00:03 to 00:05 at 24 fps.
How many frames pass between the eyes moving and the head turning?
Keep the clip local. Show me the timing before saving notes to Direction.
```

1. **Choose the lesson.** The trainer asks one question at a time. Choose notes, 2D reconstruction or 3D motion extraction.
2. **Check the evidence.** The trainer [checks your project first](skills/jeeph-packs-train/references/source-verification.md#project-scan). If it finds a match, you can use it alone or include online references. Ask for local-only research to keep the entire search offline.
3. **Approve the destination.** Review the lesson and evidence before any edits. Timing notes go under `jeeph-animation-packs-direction/references/<source>/`. Camera lessons go to Production and rig lessons to Character Model.
4. **Reuse it.** The trainer links the notes from the owning `SKILL.md` and reports the changed paths. Ask `@jeeph-packs` to use that lesson in your next shot.

Training edits local skill files. Review changes before sharing them. The [trainer](skills/jeeph-packs-train/SKILL.md) lists external helpers separately. Notes can be taken without reconstruction tools. Uploads and paid jobs require approval.

For missing sound effects, Production and Training show you the [exact Myinstants button](skills/jeeph-packs-train/references/source-verification.md#myinstants-confirmation) when online lookup is allowed. Confirm the sound before use, supply your own recording or skip the cue. Each [generation attempt](skills/jeeph-packs-train/references/training-rounds.md#generation-approval) needs separate approval.

## Optional social profiles (separate preview)

`@jeeph-packs-social` is a separate companion. To install it, copy `skills/jeeph-packs-social/` from the `jeeph-packs-social-release` checkout into the same skills directory as Jeeph Packs. All six pack skills work without it. Python 3.9+ saves preferences per operating system user.

On first social use, choose **TikTok**, **YouTube**, **Both** or **Skip**. A profile link is a local bookmark. You can skip, change profiles or forget them later. Sign-in, uploads and live metrics are unavailable in this preview.

```text
@jeeph-packs-social Compare these two analytics exports and suggest one opening to test.
@jeeph-packs-social Prepare a YouTube Shorts title and a TikTok caption for my clip.
@jeeph-packs-social Change my profile links.
```

## Optional add-on

Keep Jeeph Packs as the main project. Install sound extraction only when needed. [`@jeeph-sfx-extractor`](https://github.com/jeeph12o/jeeph-sfx-extractor) is a separate offline add-on for finding effects in local clips and syncing WAV cues to animation frames. It does not change the six core skills.

Download the [Jeeph SFX Extractor v1.0.0 ZIP](https://github.com/jeeph12o/jeeph-sfx-extractor/releases/tag/v1.0.0), then copy `skills/jeeph-sfx-extractor/` beside the Jeeph skill folders. It requires Python 3.10+, NumPy, FFmpeg and FFprobe. See its [workflow](https://github.com/jeeph12o/jeeph-sfx-extractor/blob/main/skills/jeeph-sfx-extractor/SKILL.md).

## Story and voice

Install either companion separately by copying its folder from `skills/` into the same location as Jeeph Packs.

| Companion | What it adds | Release |
| --- | --- | --- |
| [Story Writer](https://github.com/jeeph12o/tiktok-storyteller) (`@story-writer`) | Writes stories and scripts. Requires [last30days](https://github.com/mvanhorn/last30days-skill) for research before each new story. Recording and animation require an explicit request. | [v2.0.2](https://github.com/jeeph12o/tiktok-storyteller/releases/tag/v2.0.2) |
| [Story Voice](https://github.com/jeeph12o/story-voice) | Records narration or prepares supplied audio and measures the take for animation. | [v1.0.0](https://github.com/jeeph12o/story-voice/releases/tag/v1.0.0) |

With both installed, try:

```text
@jeeph-packs @story-writer @story-voice
Write a 30-second mystery about Jeeph getting a voice message from tomorrow.
Record the spoken lines with a local voice. Time the shots to the take at 24 fps.
```

## Model and licenses

The optional [Jeeph Model Pack](#model-packs) has separate terms. You can pose, edit and animate Jeeph, including for commercial renders. Credit Jeeph as the creator where reasonably practicable. Sharing or selling the source model, including modified copies, requires prior written permission. See the [full model terms](LICENSE-JEEPH.md).

The [MIT license](LICENSE) covers original skill instructions and scripts. The core download excludes character files. Link to external references unless you have permission to redistribute them.

[Credits](CREDITS.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)
