import bpy, math
from math import pi, sin, cos
from mathutils import Vector
sc=bpy.context.scene
assert not bpy.data.filepath and set(bpy.data.objects.keys())=={'Cube','Camera','Light'}
for ob in list(sc.objects): bpy.data.objects.remove(ob,do_unlink=True)
sc.name='Sora | Star sailor'
sc.render.engine='CYCLES'
sc.cycles.samples=16
sc.cycles.use_denoising=False
sc.render.resolution_percentage=100
sc.render.resolution_x=900
sc.render.resolution_y=960
sc.view_settings.view_transform='Standard'
sc.render.image_settings.file_format='PNG'
def rgba(h):
    return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def mat(n,c,shadow=None,light=None):
    m=bpy.data.materials.new(n);m.use_nodes=True
    m.diffuse_color=rgba(c)
    t=m.node_tree;t.nodes.clear()
    def add(k,x):
        a=t.nodes.new(k);a.location=(x,30);return a
    out=add('ShaderNodeOutputMaterial',720)
    e=add('ShaderNodeEmission',510);e.inputs[0].default_value=rgba(c)
    t.links.new(e.outputs[0],out.inputs[0])
    if shadow:
        geo=add('ShaderNodeNewGeometry',-480)
        dot=add('ShaderNodeVectorMath',-255);dot.operation='DOT_PRODUCT'
        dot.inputs[1].default_value=(-.47,-.63,.62)
        t.links.new(geo.outputs['Normal'],dot.inputs[0])
        ramp=add('ShaderNodeValToRGB',20);ramp.name='CelBands'
        r=ramp.color_ramp;r.interpolation='CONSTANT'
        r.elements[0].color=rgba(shadow)
        r.elements[1].position=.18;r.elements[1].color=rgba(c)
        if light:r.elements.new(.81).color=rgba(light)
        t.links.new(dot.outputs['Value'],ramp.inputs[0]);t.links.new(ramp.outputs[0],e.inputs[0])
    return m
ink=mat('Eyeliner','251e3e')
hair=mat('Midnight bob','414579','26264f','565893')
blue=mat('Indigo silk','595c9e','343568','797dc1')
glint=mat('Lavender sheen','9eaaf2')
skin=mat('Peach','ffe3d4','f6ad9c','ffecdb')
rose=mat('Blush','ff9b9e')
snow=mat('Porcelain','fffaf1','d3ddf4','ffffff')
white=mat('Catch light','ffffff')
navy=mat('Sailor collar','303764','1c2041','434e81')
tie=mat('Ribbon','999999','555555','cccccc')
gold=mat('Starlight','ffbf50','ed783b','ffef9b')
aqua=mat('Lagoon','1c91b1','156183','3bcad1')
sky=mat('Ice','7cf4ed')
bg=mat('Backdrop','a5dadd')
halo=mat('Halo','ffedc9')
def group(n):
    g=bpy.data.collections.new(n);sc.collection.children.link(g);return g
g=group('01 | Face')
def move(o,n,m):
    o.name=n;o.data.materials.append(m)
    for c in list(o.users_collection):c.objects.unlink(o)
    g.objects.link(o)
    return o
def ball(n,pos,scale,m,rot=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,location=pos)
    o=move(bpy.context.object,n,m)
    for v in o.data.vertices:
        v.co.x*=scale[0];v.co.y*=scale[1];v.co.z*=scale[2]
    o.rotation_euler.y=rot
    for p in o.data.polygons:p.use_smooth=True
    return o
def line(n,ps,m,w=.02,radii=None):
    cv=bpy.data.curves.new(n,'CURVE');cv.dimensions='3D';cv.bevel_depth=w;cv.bevel_resolution=4;cv.resolution_u=16;cv.use_fill_caps=True
    s=cv.splines.new('BEZIER');s.bezier_points.add(len(ps)-1)
    for j,p in enumerate(ps):
        q=s.bezier_points[j];q.co=p;q.handle_left_type='AUTO';q.handle_right_type='AUTO';q.radius=radii[j] if radii else 1
    o=bpy.data.objects.new(n,cv);return move(o,n,m)
def star(n,x,y,z,r,m,k=5):
    pts=[]
    for j in range(2*k):
        a=j*pi/k;d=r*(.48 if j%2 else 1)
        pts.append((d*sin(a),0,d*cos(a)))
    mesh=bpy.data.meshes.new(n);mesh.from_pydata(pts,[],[list(reversed(range(2*k)))])
    uv=mesh.uv_layers.new(name='StarUV')
    for loop in mesh.loops:
        v=mesh.vertices[loop.vertex_index].co
        uv.data[loop.index].uv=(.5+v.x/(2.1*r),.5+v.z/(2.1*r))
    o=bpy.data.objects.new(n,mesh);o.location=(x,y,z);move(o,n,m)
    md=o.modifiers.new('Depth','SOLIDIFY');md.thickness=r*.29
    md=o.modifiers.new('Soft edges','BEVEL');md.width=r*.07;md.segments=3
    return o
ball('Face',(0,0,2.46),(1.02,.86,.97),skin)
for s in [-1,1]:
    x=s*.403
    ball('Ear',(s*.99,-.1,2.28),(.165,.125,.202),skin)
    ball('Cheek',(s*.58,-.727,2.105),(.147,.069,.055),rose)
    for j in [-1,0,1]:line('Blush mark',[(s*.58+j*.061-.014,-.801,2.085),(s*.58+j*.061+.014,-.801,2.125)],snow,.007)
    ball('Lash',(x,-.789,2.374),(.236,.064,.267),ink)
    ball('Sclera',(x,-.816,2.345),(.227,.061,.245),white)
    ball('Iris rim',(x,-.864,2.366),(.177,.047,.233),ink)
    ball('Iris',(x,-.894,2.356),(.149,.037,.206),aqua)
    ball('Iris light',(x,-.925,2.26),(.114,.018,.077),sky)
    ball('Pupil',(x,-.947,2.407),(.095,.021,.149),ink)
    ball('Reflection',(x-.074,-.975,2.489),(.061,.014,.061),white)
    ball('Reflection',(x+.079,-.978,2.292),(.028,.058,.028),white)
    line('Wing',[(x-.18*s,-.94,2.51),(x,-.94,2.613),(x+.19*s,-.925,2.554),(x+.309*s,-.90,2.607)],ink,.033,[.1,.97,1.15,.02])
    line('Brow',[(x-.16*s,-.874,2.697),(x,-.89,2.75),(x+.18*s,-.869,2.714)],ink,.019,[.2,1,.07])
line('Smile',[(-.115,-.829,2.033),(0,-.84,1.992),(.115,-.829,2.033)],ink,.016,[.3,1,.3])
g=group('02 | Bob and fringe')
ball('Bob',(0,.27,2.5),(1.205,.842,1.22),hair)
ball('Crown',(0,-.003,2.99),(1.114,.802,.811),hair)
for s in [-1,1]:
    for j in range(3):
        line('Bob lock',[(s*.69,.03+j*.07,3.28),(s*(1+j*.057),-.03+j*.068,2.71),(s*(1.04+j*.05),.024+j*.044,1.979),(s*(.83+.25*j),-.18,1.23+j*.11)],blue if j==0 else hair,.287,[.55,1,.95,.025])
    line('Temple',[(s*.61,-.53,3.43),(s*.91,-.61,2.93),(s*.939,-.595,2.246),(s*.775,-.617,1.69)],hair,.175,[.87,1,1,.01])
    line('Hair glimmer',[(s*.999,-.781,2.83),(s*1.009,-.79,2.62),(s*.976,-.782,2.42)],glint,.017,[.02,1,.01])
for j,(x,end,z) in enumerate([(-.58,-.86,2.54),(-.35,-.656,2.705),(-.119,-.42,2.822),(.11,-.155,2.614),(.27,.268,2.72),(.464,.622,2.812),(.602,.876,2.549)]):
    line('Fringe %02d'%j,[(x*.46,-.39,3.634),(x,-.676,3.39),((x+end)*.51,-.837,3.068),(end,-.916,z)],blue if j in (2,5) else hair,.216,[.45,1,1.05,.012])
for x in [-.7,-.56,-.42,.44,.59]:
    line('Sheen',[(x-.044,-1.04,3.175-.31*x*x),(x,-1.058,3.199-.31*x*x),(x+.059,-1.039,3.207-.31*x*x)],glint,.031,[.05,1,.1])
line('Ahoge',[(-.118,0,3.657),(.018,.013,3.964),(.347,.01,4.006),(.406,.01,3.865)],hair,.051,[1.7,1,.6,.01])
star('Hairpin',.802,-1.053,2.921,.203,gold)
star('Hairpin small',1.002,-.992,2.69,.097,gold,4)
for x,y,z in [(.802,-1.053,2.921),(1.002,-.992,2.69)]:
    ball('Pin backing',(x,y+.461,z),(.041,.469,.041),gold)
g=group('03 | Sailor jacket')
ball('Neck',(0,0,1.496),(.229,.212,.34),skin)
ball('Coat',(0,0,.881),(.694,.446,.678),snow)
for s in [-1,1]:
    ball('Puff sleeve',(s*.626,.022,.91),(.259,.32,.435),snow,-s*.43)
    ball('Cuff',(s*.762,-.075,.601),(.204,.28,.116),navy,-s*.29)
    ball('Mitten',(s*.769,-.062,.494),(.166,.187,.191),skin)
    line('Collar',[(s*.59,-.18,1.309),(s*.45,-.379,1.24),(s*.08,-.476,.985)],navy,.145,[.81,1,.55])
    line('Piping',[(s*.646,-.33,1.277),(s*.461,-.532,1.221),(s*.12,-.57,.976)],snow,.018)
    ball('Bow wing',(s*.211,-.569,.925),(.219,.115,.155),tie,-s*.373)
    line('Ribbon tail',[(s*.06,-.539,.883),(s*.101,-.546,.712),(s*.194,-.51,.557)],tie,.086,[.5,.84,1])
ball('Knot',(0,-.678,.92),(.107,.083,.114),gold)
for z,r,d,m in [(.233,.903,.145,navy),(.163,.938,.067,gold),(.081,.96,.123,navy)]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=d,location=(0,0,z))
    ob=move(bpy.context.object,'Stand',m)
    md=ob.modifiers.new('Round','BEVEL');md.width=.021;md.segments=3
g=group('04 | Studio')
ball('Sky',(0,3,2),(8,.1,8),bg)
ball('Sun disc',(0,2.21,2.246),(1.77,.08,1.77),halo)
for x,z,r in [(-1.614,2.951,.20),(-1.805,2.622,.078),(1.635,1.859,.179),(1.872,2.247,.081),(-1.479,.93,.119),(1.385,3.531,.09)]:
    star('Twinkle',x,-.64,z,r,white if r>.1 else gold,4)
bpy.ops.object.camera_add(location=(0,-10,2.9))
cam=bpy.context.object;cam.name='Portrait';cam.data.type='ORTHO';cam.data.ortho_scale=4.62
cam.rotation_euler=(Vector((0,0,2.026))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.camera=cam
print('BAM_OK',len(sc.objects), 'objects',len(bpy.data.materials),'materials')
# An editable second expression on the smile spline.
mouth=bpy.data.objects['Smile']
mouth.shape_key_add(name='Basis')
key=mouth.shape_key_add(name='Grin')
for i,p in enumerate(key.data):
    dz=.039 if i!=1 else -.013
    p.co.z+=dz
    p.handle_left.z+=dz
    p.handle_right.z+=dz
key.value=.38
for area in bpy.context.screen.areas if bpy.context.screen else []:
    if area.type=='VIEW_3D':
        a=area.spaces.active
        a.region_3d.view_perspective='CAMERA'
        a.overlay.show_overlays=False
        a.shading.color_type='MATERIAL'
        a.shading.light='FLAT'
print('BAM_OK expression',key.name,key.value)
