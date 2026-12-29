"""Helium Sunlight: Blender 5.2 lighting for a fresh scene. Never saves files."""

from math import radians

import bpy
from mathutils import Matrix, Vector


def _world():
    world = bpy.data.worlds.new('Helium • Morning sky')
    tree = world.node_tree
    path = tree.nodes.new('ShaderNodeLightPath')
    path.location = (-820, 150)
    mix = tree.nodes.new('ShaderNodeMixRGB')
    mix.location = (-550, 150)
    mix.inputs[1].default_value = (.036, .045, .067, 1)
    mix.inputs[2].default_value = (11.2, 9.65, 6.85, 1)
    tree.links.new(path.outputs['Is Camera Ray'], mix.inputs[0])
    tree.links.new(mix.outputs[0], tree.nodes['Background'].inputs['Color'])
    return world


def _air(scale):
    material = bpy.data.materials.new('Helium • Morning air')
    tree = material.node_tree
    tree.nodes.clear()
    output = tree.nodes.new('ShaderNodeOutputMaterial')
    output.location = (350, 0)
    volume = tree.nodes.new('ShaderNodeVolumePrincipled')
    volume.inputs['Density'].default_value = .115 / scale
    volume.inputs['Color'].default_value = (1, .92, .78, 1)
    volume.inputs['Anisotropy'].default_value = .68
    tree.links.new(volume.outputs['Volume'], output.inputs['Volume'])
    return material


def _shadow_material():
    """Shape the shafts without drawing a window on an open set."""
    material = bpy.data.materials.new('Helium • Shadow only')
    tree = material.node_tree
    tree.nodes.clear()
    output = tree.nodes.new('ShaderNodeOutputMaterial')
    mix = tree.nodes.new('ShaderNodeMixShader')
    path = tree.nodes.new('ShaderNodeLightPath')
    clear = tree.nodes.new('ShaderNodeBsdfTransparent')
    solid = tree.nodes.new('ShaderNodeBsdfDiffuse')
    output.location, mix.location = (260, 0), (0, 0)
    path.location, clear.location, solid.location = (-300, 340), (-300, 0), (-300, -170)
    tree.links.new(path.outputs['Is Shadow Ray'], mix.inputs[0])
    tree.links.new(clear.outputs[0], mix.inputs[1])
    tree.links.new(solid.outputs[0], mix.inputs[2])
    tree.links.new(mix.outputs[0], output.inputs['Surface'])
    return material


def _finish(scene):
    tree = bpy.data.node_groups.new('Helium • Warm highlights', 'CompositorNodeTree')
    tree.interface.new_socket(name='Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    layers = tree.nodes.new('CompositorNodeRLayers')
    glare = tree.nodes.new('CompositorNodeGlare')
    balance = tree.nodes.new('CompositorNodeColorBalance')
    output = tree.nodes.new('NodeGroupOutput')
    for key, value in [('Type', 'Bloom'), ('Threshold', 1.6), ('Size', .55),
                       ('Strength', .28), ('Quality', 'High')]:
        glare.inputs[key].default_value = value
    grade = {'Lift': (.99, .99, 1.01, 1), 'Gamma': (1.02, 1, .98, 1),
             'Gain': (1.05, 1.01, .95, 1)}
    for socket in balance.inputs:
        if socket.type == 'RGBA' and socket.name in grade:
            socket.default_value = grade[socket.name]
    for i, node in enumerate((layers, glare, balance, output)):
        node.location = (310 * i, 0)
        if i:
            tree.links.new(previous.outputs['Image'], node.inputs['Image'])
        previous = node
    scene.compositing_node_group = tree
    scene.render.use_compositing = True


def apply_render(scene, *, origin=(0, 0, 0), scale=1.0, yaw=0.0, cutters=True):
    """Light a new set. Origin is the action's base; yaw is in degrees about Z.

    One unit of scale matches a 0.32 m bowl seen from roughly 0.65 m.
    Set cutters=False when real scenery already breaks up the light.
    """
    if not 0 < scale < float('inf'):
        raise ValueError('Use a positive, finite scene scale.')
    for collection in scene.collection.children:
        if collection.get('jeeph_sunlight'):
            return collection  # Keep artist adjustments on subsequent runs.
    if scene.compositing_node_group or any(o.type == 'LIGHT' for o in scene.objects):
        raise ValueError('Use a fresh scene without lights or a compositor. Remove the startup light first.')

    origin = Vector(origin)
    rotation = Matrix.Rotation(radians(yaw), 3, 'Z')
    rig = bpy.data.collections.new('Helium • Sunlight')
    scene.collection.children.link(rig)

    def add(name, data, position):
        obj = bpy.data.objects.new(name, data)
        rig.objects.link(obj)
        obj.location = origin + rotation @ Vector(position) * scale
        return obj

    def light(name, kind, position, target, color, energy, volume, size):
        data = bpy.data.lights.new(name, kind)
        obj = add(name, data, position)
        direction = rotation @ (Vector(target) - Vector(position))
        obj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
        data.color = color
        data.energy = energy if kind == 'SUN' else energy * scale ** 2
        data.use_shadow = True
        data.shadow_maximum_resolution = .001 * scale
        data.volume_factor = volume
        if kind == 'SUN':
            data.angle = radians(size)
        elif kind == 'SPOT':
            data.shadow_soft_size = size * scale
            data.spot_size = radians(35)
            data.spot_blend = .72
        else:
            data.shape = 'DISK'
            data.size = size * scale

    def box(name, position, dimensions, material):
        mesh = bpy.data.meshes.new(name)
        corners = [(x, y, z) for z in (-.5, .5)
                   for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]
        mesh.from_pydata(corners, [], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
                                      (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
        mesh.materials.append(material)
        obj = add(name, mesh, position)
        obj.rotation_euler = rotation.to_euler()
        obj.scale = Vector(dimensions) * scale
        obj.display_type = 'WIRE'

    scene.world = _world()
    scene.render.engine = 'BLENDER_EEVEE'
    ee = scene.eevee
    ee.taa_render_samples = 64
    ee.use_raytracing = True
    ee.use_fast_gi = True
    ee.fast_gi_method = 'AMBIENT_OCCLUSION_ONLY'
    ee.fast_gi_distance = .09 * scale
    ee.use_shadows = True
    ee.shadow_resolution_scale = 1
    ee.use_volumetric_shadows = True
    ee.use_volume_custom_range = True
    ee.volumetric_start = .025 * scale
    ee.volumetric_end = 1.87 * scale
    ee.volumetric_sample_distribution = .56
    ee.volumetric_tile_size = '4'
    ee.volumetric_samples = 88
    ee.volumetric_shadow_samples = 32
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    scene.view_settings.exposure = -.92

    source, aim = (-.87, 2.64, 1.996), (-.023, -.046, .056)
    light('Morning sun', 'SUN', source, aim, (1, .84, .56), 5.85, .6, 1.2)
    light('Golden shafts', 'SPOT', source, aim, (1, .82, .48), 2750, 2.48, .04)
    light('Sky bounce', 'AREA', (-.17, .54, .647), (0, 0, .056), (.78, .87, 1), 2.9, 0, .83)
    light('Room bounce', 'AREA', (.35, -.43, .57), (0, 0, .066), (1, .86, .709), 1.75, 0, .87)
    box('Morning haze', (0, -.075, .454), (4.2, 1.54, 1.47), _air(scale))
    if cutters:
        shadow = _shadow_material()
        for x in (-.455, .088, .418):
            box('Shaft divider', (x, .709, .78), (.042, .087, 1.19), shadow)
        box('Shaft crossbar', (0, .708, .97), (2.35, .081, .041), shadow)
    _finish(scene)
    rig['jeeph_sunlight'] = True
    return rig


def apply_preview():
    """Show the actual lights, world and camera composite in the viewport."""
    for screen in bpy.data.screens:
        if screen != bpy.context.screen and screen.name not in {'Layout', 'Shading'}:
            continue
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                shading = area.spaces.active.shading
                shading.type = 'RENDERED'
                shading.use_scene_lights_render = True
                shading.use_scene_world_render = True
                shading.use_compositor = 'CAMERA'
                area.tag_redraw()


if __name__ == '__main__':
    apply_render(bpy.context.scene)
    apply_preview()
