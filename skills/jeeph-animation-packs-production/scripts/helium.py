"""Soft lighting for a new Jeeph Packs scene in Blender 5.2. Never saves files."""

from pathlib import Path

import bpy


def _forest():
    for light in bpy.context.preferences.studio_lights:
        if light.type == 'WORLD' and light.name == 'forest.exr' and Path(light.path).is_file():
            return light
    raise RuntimeError("Blender's forest.exr studio light is missing. Check the Blender installation.")


def apply_preview():
    """Match Material Preview in the current workspace, Layout and Shading."""
    light = _forest()
    for screen in bpy.data.screens:
        if screen != bpy.context.screen and screen.name not in {'Layout', 'Shading'}:
            continue
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                shading = area.spaces.active.shading
                shading.type = 'MATERIAL'
                shading.use_scene_lights = False
                shading.use_scene_world = False
                shading.studio_light = light.name
                shading.studiolight_intensity = 1.0
                shading.studiolight_rotate_z = 0.0
                area.tag_redraw()


def _make_world():
    # A dedicated world keeps the original node tree and any other users intact.
    image = bpy.data.images.load(_forest().path, check_existing=True)
    if not image.packed_file:
        image.pack()
    world = bpy.data.worlds.new('Jeeph • Helium')
    world['jeeph_helium'] = True
    world.sun_threshold = 0.0  # Keep the HDRI diffuse; no extra hard EEVEE sun.
    nodes = world.node_tree.nodes
    link = world.node_tree.links.new
    nodes.clear()

    def node(kind, x, y):
        item = nodes.new(kind)
        item.location = (x, y)
        return item

    # Light and reflect the environment without putting a forest in the shot.
    rays = node('ShaderNodeLightPath', -750, 440)
    sky = node('ShaderNodeTexEnvironment', -750, 0)
    sky.image = image
    mix = node('ShaderNodeMixRGB', -350, 140)
    mix.inputs[2].default_value = (0.55, 0.55, 0.55, 1)
    link(rays.outputs['Is Camera Ray'], mix.inputs[0])
    link(sky.outputs['Color'], mix.inputs[1])
    background = node('ShaderNodeBackground', -100, 140)
    background.inputs['Strength'].default_value = 1.0
    link(mix.outputs[0], background.inputs['Color'])
    output = node('ShaderNodeOutputWorld', 150, 140)
    link(background.outputs[0], output.inputs['Surface'])
    return world


def apply_render(scene):
    """Set the starting world, engine and grade. Leave objects and materials alone."""
    if not (scene.world and scene.world.get('jeeph_helium')):
        scene.world = _make_world()
    scene.render.engine = 'BLENDER_EEVEE'
    scene.eevee.taa_render_samples = 64
    scene.eevee.use_raytracing = True
    scene.eevee.use_fast_gi = True
    scene.eevee.fast_gi_method = 'AMBIENT_OCCLUSION_ONLY'
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    scene.view_settings.exposure = -0.7


if __name__ == '__main__':
    apply_render(bpy.context.scene)
    apply_preview()
