import bpy
from lc_year import Y99
def mat(name, col, metal=0, rough=.5, coat=0, trans=0, ior=1.5, emit=None, alpha=1, flake=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; I = b.inputs
    c = [((v/255)/12.92 if v/255 <= .04045 else ((v/255+.055)/1.055)**2.4) for v in col]+[1]
    I['Base Color'].default_value = c; I['Metallic'].default_value = metal; I['Roughness'].default_value = rough; I['IOR'].default_value = ior
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .03; I['Transmission Weight'].default_value = trans; I['Alpha'].default_value = alpha
    if emit: I['Emission Color'].default_value = c; I['Emission Strength'].default_value = emit
    m.diffuse_color = c[:3]+[alpha]; m.metallic = metal; m.roughness = rough; return m
# 1999: Riverrock Green Mica, one of the eight colors in the 1999 brochure, which lists no silver. The value is an estimate from the brochure
PAINT = mat('Paint', (88,96,80) if Y99 else (166,169,172), .85, .3, 1)
# 1999: the bumpers and the side moldings of a Riverrock Green truck are a dark gray-green. An estimate from the photos in the 1999 brochure.
PAINT2 = mat('Lower trim paint', (78,82,74) if Y99 else (124,121,117), .8, .36, .8)
BLACK = mat('Black trim', (14,14,15), 0, .45)
GLOSSBLK = mat('Black window frame', (9,9,10), 0, .22, .3)
RUBBER = mat('Rubber', (17,17,18), 0, .82)
CHROME = mat('Chrome', (225,227,230), 1, .07)
SATIN = mat('Satin silver', (150,152,156), .9, .3)
ALLOY = mat('Alloy wheel', (176,178,182), .95, .24, .5)
DARK = mat('Underbody', (20,20,21), .1, .8)
STEEL = mat('Steel', (120,120,122), 1, .38)
GLASS = mat('Glass', (205,222,214), 0, .01, 0, 1, 1.05)
PRIVACY = mat('Privacy glass', (52,58,56), 0, .01, 0, .93, 1.05)
LENS = mat('Clear lens', (240,244,248), 0, .02, 0, 1, 1.08)
RED = mat('Red lens', (190,8,14), 0, .12, .8, .35, 1.3)
AMBER = mat('Amber lens', (240,110,10), 0, .15, .6, .4, 1.3)
# 1999: the lens of the front corner lamp is a light amber that shows the lamp behind it. An estimate from Toyota's press photo of the 1999 truck.
AMBER99 = mat('Corner lamp lens', (248,160,40), 0, .1, .6, .7, 1.3)
WHITEL = mat('Reverse lens', (235,238,240), 0, .15, .6, .5, 1.3)
LED = mat('LED', (255,40,35), 0, .3, 0, 0, 1.5, .35)
REFL = mat('Lamp reflector', (222,226,230), 1, .13)
LEATHER = mat('Interior leather', (172,153,130), 0, .55)
DASH = mat('Interior dash', (166,146,122), 0, .65)
CARPET = mat('Carpet', (122,105,82), 0, .95)
WOOD = mat('Wood trim', (78,42,22), 0, .25, .8)
RESERV = mat('Reservoir plastic', (222,220,206), 0, .38, .2)
BRASS = mat('Plated fitting', (176,160,112), 1, .34)
PLATE = mat('Plate', (228,230,232), 0, .4)
