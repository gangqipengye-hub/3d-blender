import bpy
sc=bpy.context.scene
sc.render.resolution_percentage=100
sc.render.filepath='OUTPUT_BASE/Before.png'
bpy.ops.render.render(write_still=True)
print('BAM_OK', tuple(bpy.data.materials['Ribbon'].diffuse_color))
