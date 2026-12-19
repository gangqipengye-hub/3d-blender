import bpy
sc=bpy.context.scene
sc.render.resolution_percentage=100
sc.render.filepath='OUTPUT_BASE/Sora.png'
bpy.ops.render.render(write_still=True)
sc.render.filepath='//Sora-rerender.png'
bpy.ops.wm.save_as_mainfile(filepath='OUTPUT_BASE/Sora.blend',compress=True)
print('BAM_OK',bpy.data.filepath,len(sc.objects))
