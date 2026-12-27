"""PBR materials: flat presets plus procedural ones (bake those before export)."""
import bpy

__all__ = ['material', 'preset', 'PRESETS', 'wood', 'noisy', 'brick', 'hex_color',
           'tin', 'water_rippled', 'terrain_blend', 'striped_or_spotted']


def hex_color(h):
    """'#RRGGBB' (sRGB) to the linear RGB that Blender expects."""
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)


def material(name, color, rough=0.5, metal=0.0, emit=0.0, transmission=0.0, alpha=1.0,
             coat=0.0, ior=1.45):
    if isinstance(color, str):
        color = hex_color(color)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    values = {'Base Color': (*color, 1), 'Roughness': rough, 'Metallic': metal, 'IOR': ior,
              'Transmission Weight': transmission, 'Alpha': alpha, 'Coat Weight': coat}
    if emit:
        values.update({'Emission Color': (*color, 1), 'Emission Strength': emit})
    for key, value in values.items():
        b.inputs[key].default_value = value
    if alpha < 1:
        m.surface_render_method = 'BLENDED'
    return m


PRESETS = {
    'car_paint':  dict(color='#B3121F', rough=0.25, metal=0.4, coat=1.0),
    'steel':      dict(color='#9A9DA1', rough=0.35, metal=1.0),
    'chrome':     dict(color='#E6E8EA', rough=0.08, metal=1.0),
    'gold':       dict(color='#FFD279', rough=0.22, metal=1.0),
    'copper':     dict(color='#C87A50', rough=0.3, metal=1.0),
    'dark_metal': dict(color='#2E3033', rough=0.45, metal=1.0),
    'rubber':     dict(color='#17181A', rough=0.85),
    'plastic':    dict(color='#2F6FDB', rough=0.4),
    'ceramic':    dict(color='#EDE8DF', rough=0.12, coat=0.5),
    'glass':      dict(color='#BFD8E6', rough=0.03, transmission=0.9),
    'leather':    dict(color='#5A3420', rough=0.55),
    'fabric':     dict(color='#55606E', rough=0.95),
    'skin':       dict(color='#C68A6A', rough=0.5),
    'foliage':    dict(color='#3E7A2E', rough=0.7),
    'soil':       dict(color='#5B432E', rough=0.95),
    'water':      dict(color='#2E86A8', rough=0.05, transmission=0.6, ior=1.33),
    'lamp':       dict(color='#FFD9A0', emit=4.0),
}


def preset(kind, name=None, **override):
    return material(name or kind, **{**PRESETS[kind], **override})


def noisy(name, color_a, color_b, scale=8.0, rough=0.7, bump=0.3, stretch=(1, 1, 1), metal=0.0):
    """Two-tone noise with bump: stone, concrete, plaster, rust, grass, terrain."""
    m = material(name, color_a, rough, metal)
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    coord, mapping = n.new('ShaderNodeTexCoord'), n.new('ShaderNodeMapping')
    tex, ramp, bmp = n.new('ShaderNodeTexNoise'), n.new('ShaderNodeValToRGB'), n.new('ShaderNodeBump')
    mapping.inputs['Scale'].default_value = stretch
    tex.inputs['Scale'].default_value = scale
    tex.inputs['Detail'].default_value = 8
    for stop, pos, col in zip(ramp.color_ramp.elements, (0.38, 0.64), (color_a, color_b)):
        stop.position = pos
        stop.color = (*(hex_color(col) if isinstance(col, str) else col), 1)
    bmp.inputs['Strength'].default_value = bump
    bmp.inputs['Distance'].default_value = 0.02
    l.new(coord.outputs['Object'], mapping.inputs['Vector'])
    l.new(mapping.outputs[0], tex.inputs['Vector'])
    l.new(tex.outputs['Fac'], ramp.inputs['Fac'])
    l.new(ramp.outputs['Color'], b.inputs['Base Color'])
    l.new(tex.outputs['Fac'], bmp.inputs['Height'])
    l.new(bmp.outputs[0], b.inputs['Normal'])
    return m


def wood(name='wood', light='#B07B45', dark='#6B4222', scale=6.0, rough=0.45):
    """Grain running along Z of the object's local space."""
    return noisy(name, dark, light, scale, rough, 0.08, stretch=(5, 5, 0.35))


def brick(name='brick', color='#9C4A34', mortar='#C9C1B4', scale=4.0):
    m = material(name, color, 0.85)
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    coord, sep = n.new('ShaderNodeTexCoord'), n.new('ShaderNodeSeparateXYZ')
    add, comb = n.new('ShaderNodeMath'), n.new('ShaderNodeCombineXYZ')
    tex, bmp = n.new('ShaderNodeTexBrick'), n.new('ShaderNodeBump')
    l.new(coord.outputs['Object'], sep.inputs[0])
    l.new(sep.outputs['X'], add.inputs[0])       # x + y, so side walls get bricks too
    l.new(sep.outputs['Y'], add.inputs[1])
    l.new(add.outputs[0], comb.inputs['X'])
    l.new(sep.outputs['Z'], comb.inputs['Y'])
    l.new(comb.outputs[0], tex.inputs['Vector'])
    tex.inputs['Scale'].default_value = scale
    tex.inputs['Color1'].default_value = (*hex_color(color), 1)
    tex.inputs['Color2'].default_value = (*(v * 0.7 for v in hex_color(color)), 1)
    tex.inputs['Mortar'].default_value = (*hex_color(mortar), 1)
    bmp.inputs['Strength'].default_value = 0.5
    bmp.inputs['Distance'].default_value = 0.01
    bmp.invert = True
    l.new(tex.outputs['Color'], b.inputs['Base Color'])
    l.new(tex.outputs['Fac'], bmp.inputs['Height'])
    l.new(bmp.outputs[0], b.inputs['Normal'])
    return m


def tin(name='tin', color='#9BA3AB', weathered=False, rust_color='#7A3E24'):
    """Corrugated galvanized tin sheet with optional rust weathering."""
    if weathered:
        return noisy(name, color, rust_color, scale=5.5, rough=0.62, bump=0.18,
                     stretch=(1.0, 1.0, 1.0), metal=0.58)
    return noisy(name, color, '#B4BCC4', scale=10.0, rough=0.38, bump=0.06,
                 stretch=(1.0, 2.5, 1.0), metal=0.92)


def water_rippled(name='water_rippled', color='#235D6B', scale=18.0, bump=0.08):
    """Reflective water surface with procedural ripples (ponds, rivers, paddy fields)."""
    m = material(name, color, rough=0.05, transmission=0.65, ior=1.333)
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    coord, tex, bmp = n.new('ShaderNodeTexCoord'), n.new('ShaderNodeTexNoise'), n.new('ShaderNodeBump')
    tex.inputs['Scale'].default_value = scale
    tex.inputs['Detail'].default_value = 6.0
    bmp.inputs['Strength'].default_value = bump
    bmp.inputs['Distance'].default_value = 0.015
    l.new(coord.outputs['Object'], tex.inputs['Vector'])
    l.new(tex.outputs['Fac'], bmp.inputs['Height'])
    l.new(bmp.outputs[0], b.inputs['Normal'])
    return m


def terrain_blend(name='terrain', grass='#4E7A32', dirt='#755B3D', rock='#6E6A63', scale=0.35):
    """Auto slope/height terrain shader blending grass (flat), dirt (mid), and rock (steep)."""
    m = material(name, grass, rough=0.92)
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    geom = n.new('ShaderNodeNewGeometry')
    sep_n = n.new('ShaderNodeSeparateXYZ')
    noise_t = n.new('ShaderNodeTexNoise')
    noise_t.inputs['Scale'].default_value = scale * 12.0
    noise_t.inputs['Detail'].default_value = 6.0

    ramp_slope = n.new('ShaderNodeValToRGB')
    ramp_slope.color_ramp.elements[0].position = 0.62
    ramp_slope.color_ramp.elements[0].color = (*hex_color(rock), 1)
    e_mid = ramp_slope.color_ramp.elements.new(0.76)
    e_mid.color = (*hex_color(dirt), 1)
    ramp_slope.color_ramp.elements[-1].position = 0.88
    ramp_slope.color_ramp.elements[-1].color = (*hex_color(grass), 1)

    mix_ao = n.new('ShaderNodeMix')
    mix_ao.data_type = 'RGBA'
    mix_ao.blend_type = 'MULTIPLY'
    mix_ao.inputs['Factor'].default_value = 0.18
    ao = n.new('ShaderNodeAmbientOcclusion')
    ao.inputs['Distance'].default_value = 0.5

    bmp = n.new('ShaderNodeBump')
    bmp.inputs['Strength'].default_value = 0.25
    bmp.inputs['Distance'].default_value = 0.04

    l.new(geom.outputs['Normal'], sep_n.inputs['Vector'])
    l.new(sep_n.outputs['Z'], ramp_slope.inputs['Fac'])
    l.new(ramp_slope.outputs['Color'], mix_ao.inputs['A'])
    l.new(ao.outputs['Color'], mix_ao.inputs['B'])
    l.new(mix_ao.outputs['Result'], b.inputs['Base Color'])
    l.new(geom.outputs['Position'], noise_t.inputs['Vector'])
    l.new(noise_t.outputs['Fac'], bmp.inputs['Height'])
    l.new(bmp.outputs['Normal'], b.inputs['Normal'])
    return m


def striped_or_spotted(name='pattern', base='#D87A28', mark='#1E1B18', mode='stripes', scale=14.0):
    """Procedural coat pattern for Bengal tigers (stripes), cheetahs/leopards (spots), zebras."""
    m = material(name, base, rough=0.72)
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    coord = n.new('ShaderNodeTexCoord')
    ramp = n.new('ShaderNodeValToRGB')
    if mode == 'spots':
        tex = n.new('ShaderNodeTexVoronoi')
        tex.inputs['Scale'].default_value = scale
        ramp.color_ramp.elements[0].position = 0.22
        ramp.color_ramp.elements[0].color = (*hex_color(mark), 1)
        ramp.color_ramp.elements[1].position = 0.34
        ramp.color_ramp.elements[1].color = (*hex_color(base), 1)
        l.new(coord.outputs['Object'], tex.inputs['Vector'])
        l.new(tex.outputs['Distance'], ramp.inputs['Fac'])
    else:
        tex = n.new('ShaderNodeTexWave')
        tex.wave_type = 'BANDS'
        tex.bands_direction = 'Y'
        tex.inputs['Scale'].default_value = scale * 0.45
        tex.inputs['Distortion'].default_value = 6.0
        tex.inputs['Detail'].default_value = 4.0
        ramp.color_ramp.elements[0].position = 0.32
        ramp.color_ramp.elements[0].color = (*hex_color(mark), 1)
        ramp.color_ramp.elements[1].position = 0.46
        ramp.color_ramp.elements[1].color = (*hex_color(base), 1)
        l.new(coord.outputs['Object'], tex.inputs['Vector'])
        l.new(tex.outputs['Fac'], ramp.inputs['Fac'])
    l.new(ramp.outputs['Color'], b.inputs['Base Color'])
    return m
