![Jeeph Packs — Animation skills for OpenCode](docs/jeeph-packs.svg)

<p align="center">
  <strong><a href="https://github.com/jeeph12o/jeeph-packs/releases/download/v1.0.0/jeeph-packs-v1.0.0.zip">Download v1.0.0</a></strong>
  &nbsp; · &nbsp; <a href="#install">Install</a>
  &nbsp; · &nbsp; <a href="#skills">Skills</a>
  &nbsp; · &nbsp; <a href="#story-and-voice">Story and voice</a>
  &nbsp; · &nbsp; <a href="docs/dependencies.md">Dependencies</a>
</p>

**Jeeph Packs** helps animators plan character performances and build shots in Blender with [OpenCode](https://opencode.ai/). Describe a scene and ask for key poses, timing in frames, rig checks or a camera and lighting plan. The pack includes five skills and the editable [Jeeph character model](skills/jeeph-animation-packs-character-model/references/roblox/models.md).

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

1. Download `jeeph-packs-v1.0.0.zip` from the [release page](https://github.com/jeeph12o/jeeph-packs/releases/tag/v1.0.0) and extract it.
2. Copy all five folders **inside** [`skills/`](skills/) to one of the locations below. Keep the folder names and contents intact so the skills can find one another.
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
| [`@jeeph-packs`](skills/jeeph-packs/SKILL.md) | Coordinate a shot across skills or organize references by source. |
| [`@jeeph-animation-packs-character-model`](skills/jeeph-animation-packs-character-model/SKILL.md) | Build a character, set up facial controls and check deformation. |
| [`@jeeph-animation-packs-direction`](skills/jeeph-animation-packs-direction/SKILL.md) | Block poses, time dialogue and choreograph movement. |
| [`@jeeph-animation-packs-production`](skills/jeeph-animation-packs-production/SKILL.md) | Stage a scene, frame the action and plan lights, effects and renders. |
| [`@jeeph-packs-animation`](skills/jeeph-packs-animation/SKILL.md) | Run older prompts through Animation Direction. |

**External tools.** The v1.0.0 controller checks `browser` and `watch` at startup for web and video research. See the [dependency guide](docs/dependencies.md) for production tools.

## Story and voice

Install either companion separately by copying its folder from `skills/` into the same location as Jeeph Packs.

| Companion | What it adds | Release |
| --- | --- | --- |
| [TikTok Storyteller](https://github.com/jeeph12o/tiktok-storyteller) | Writes original short stories, hooks, spoken lines and timed shot lists. | [v1.0.0](https://github.com/jeeph12o/tiktok-storyteller/releases/tag/v1.0.0) |
| [Story Voice](https://github.com/jeeph12o/story-voice) | Records narration or prepares supplied audio and measures the take for animation. | [v1.0.0](https://github.com/jeeph12o/story-voice/releases/tag/v1.0.0) |

With both installed, try:

```text
@jeeph-packs @tiktok-storyteller @story-voice
Write a 30-second mystery about Jeeph getting a voice message from tomorrow.
Record the spoken lines with a local voice. Time the shots to the take at 24 fps.
```

The controller on `main` can select either companion when you request its task. With the original Jeeph Packs v1.0.0 ZIP, mention the companions explicitly as shown above.

## Model and licenses

Open [Jeeph.blend](skills/jeeph-animation-packs-character-model/assets/roblox/Jeeph.blend) in Blender. You can pose, edit and animate Jeeph, including for commercial renders. Credit Jeeph as the creator where reasonably practicable. Sharing or selling the source model, including modified copies, requires prior written permission. See the [full model terms](LICENSE-JEEPH.md).

The [MIT license](LICENSE) covers original skill instructions and scripts. Cinder and third-party media are excluded. Link to external references unless you have permission to redistribute them.

[Credits](CREDITS.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)
