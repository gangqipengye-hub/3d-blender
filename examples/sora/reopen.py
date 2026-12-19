import bpy
s=bpy.context.scene
assert s.name=='Sora | Star sailor'
assert len(s.objects)==90
assert bpy.data.objects['Smile'].data.shape_keys.key_blocks['Grin'].value>.37
assert bpy.data.materials['Ribbon'].node_tree.nodes['CelBands'].color_ramp.elements[1].color[0]>.95
assert not bpy.data.libraries and s.camera.name=='Portrait'
print('REOPEN_OK',len(s.objects),len({m.name for o in s.objects for m in o.material_slots}),s.render.engine)
