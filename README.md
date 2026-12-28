# Jeeph Packs

Reusable OpenCode skills for character modeling, animation direction, and Blender scene production. This release is **v1.0.0**.

## Install

1. Download this repository as a ZIP and extract it.
2. Copy the five directories inside `skills/` into your OpenCode global skills directory (`~/.config/opencode/skills/`). On Windows, this is commonly `%USERPROFILE%\.config\opencode\skills\`.
3. Keep each skill directory name intact. The legacy `jeeph-packs-animation` redirect is included for compatibility.
4. Restart or reload OpenCode if the skills do not appear, then invoke `@jeeph-packs`.

## Included skills

- `jeeph-packs` — workflow routing and source organization
- `jeeph-packs-animation` — legacy animation redirect
- `jeeph-animation-packs-direction` — acting, choreography, timing and lip sync
- `jeeph-animation-packs-production` — scenes, cameras, lighting, effects and rendering
- `jeeph-animation-packs-character-model` — character design, Blender models and rigging guidance

## Dependencies

The pack expects the OpenCode `browser` and `watch` skills for web-reference and video-research workflows. Blender, HyperFrames and specialized framing tools are needed only for workflows that use them. See `docs/dependencies.md`.

## Assets and third-party references

The character-model skill includes the Jeeph Blender model. Its use is governed by [`LICENSE-JEEPH.md`](LICENSE-JEEPH.md), separately from the MIT-licensed skill instructions and scripts. Cinder and third-party media are not bundled. Source-specific guidance should cite and link to references; only add third-party material when its license or written permission allows redistribution.

## License

Original skill instructions and scripts are MIT licensed; see `LICENSE`. Jeeph.blend has separate terms in `LICENSE-JEEPH.md`. No license for third-party materials is implied.
