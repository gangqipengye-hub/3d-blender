import bpy
m=bpy.data.materials['Ribbon']
old=tuple(m.diffuse_color)
r=m.node_tree.nodes['CelBands'].color_ramp
for e,c in zip(r.elements,[(.55,.026,.073,1),(.953,.106,.162,1),(1,.29,.257,1)]):e.color=c
m.diffuse_color=r.elements[1].color
assert old!=tuple(m.diffuse_color)
print('BAM_OK',old,'=>',tuple(m.diffuse_color))
