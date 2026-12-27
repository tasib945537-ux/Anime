import bpy, math
from mathutils import Vector

# SABR opening environment teaser — procedural Blender scene.
# Render: blender -b --python scripts/blender/opening_teaser.py
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def mat(name, color, rough=0.8, metallic=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*color, 1)
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = metallic
    return m

sand = mat("Warm sandstone", (0.48, 0.34, 0.22))
stone = mat("Old limestone", (0.34, 0.32, 0.29))
roof = mat("Deep clay roof", (0.20, 0.16, 0.14))
water = mat("Canal blue", (0.035, 0.22, 0.30), 0.22, 0.25)
grass = mat("Riverbank green", (0.16, 0.25, 0.14))
wood = mat("Dark aged wood", (0.18, 0.095, 0.045))
gold = mat("Sunlit brass", (0.55, 0.34, 0.10), 0.35, 0.65)

def cube(name, loc, scale, material, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new("Soft stone edges","BEVEL"); mod.width=bevel; mod.segments=3
        o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
    return o

def uv(name, loc, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material)
    bpy.ops.object.shade_smooth(); return o

# Broad river valley and winding canal.
cube("Nuran valley",(0,0,-0.65),(42,34,1),grass)
cube("Canal bed",(0,-5,-0.10),(42,5,0.45),stone,0.18)
cube("Canal water",(0,-5,0.14),(42,4.2,0.12),water,0.12)
for x in range(-19,20,4):
    cube("Canal coping",(x,-7.35,0.38),(3.8,0.28,0.35),sand,0.08)
    cube("Canal coping",(x,-2.65,0.38),(3.8,0.28,0.35),sand,0.08)

# Old water storehouse with a recessed dark doorway.
cube("Storehouse foundation",(0,1.5,0.45),(9,7,0.8),stone,0.18)
cube("Storehouse left wall",(-4.15,1.5,2.65),(0.7,7,4.2),sand,0.12)
cube("Storehouse right wall",(4.15,1.5,2.65),(0.7,7,4.2),sand,0.12)
cube("Storehouse rear wall",(0,4.65,2.65),(8.6,0.7,4.2),sand,0.12)
cube("Storehouse lintel",(0,-1.7,4.55),(8.8,0.7,0.7),stone,0.12)
cube("Shadowed doorway",(0,-1.76,2.2),(2.5,0.12,3.7),wood,0.04)
cube("Ancient door",(0,-1.9,2.15),(2.15,0.16,3.45),wood,0.04)
for x in [-0.7,0,0.7]:
    cube("Door vertical brace",(x,-2.0,2.15),(0.08,0.06,3.25),gold,0.02)
uv("Door brass handle",(0.72,-2.12,2.0),(0.11,0.07,0.11),gold)

# Roof as a simple pitched pair of slabs.
for side in [-1,1]:
    roof_piece=cube("Pitched roof",(side*2.15,1.5,5.0),(5.0,8.0,0.35),roof,0.08)
    roof_piece.rotation_euler[1]=side*math.radians(25)

# Distant layered hills.
for i in range(9):
    x=-22+i*5.5
    h=5.0+(i%3)*1.8
    hill=uv("Distant Nuran hill",(x,13,-0.4),(5.0,4.0,h),stone if i%2 else sand)
    hill.scale.z*=1.0

# A few village buildings.
for x,y,s in [(-11,2,1.0),(11,5,0.9),(-14,8,0.8),(14,-1,0.85)]:
    cube("Village house",(x,y,1.0),(4*s,3*s,2*s),sand,0.1)
    r=cube("Village roof",(x,y,2.35*s),(4.5*s,3.4*s,0.35*s),roof,0.06)
    r.rotation_euler[1]=math.radians(8)

# Atmospheric sun and world.
world=bpy.context.scene.world
world.color=(0.12,0.16,0.22)
world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.22,0.30,1)
world.node_tree.nodes["Background"].inputs[1].default_value=0.55

bpy.ops.object.light_add(type="AREA", location=(-8,-4,13))
key=bpy.context.object; key.name="Soft morning sun"; key.data.energy=1800; key.data.shape="DISK"; key.data.size=9
key.rotation_euler=(math.radians(25),0,math.radians(-25))

# Camera: a gentle aerial push toward the old storehouse.
bpy.ops.object.camera_add(location=(15,-22,13))
cam=bpy.context.object; cam.name="Opening camera"
def aim(obj, point):
    obj.rotation_euler=(Vector(point)-obj.location).to_track_quat("-Z","Y").to_euler()
aim(cam,(0,0,1.7))
bpy.context.scene.camera=cam
cam.keyframe_insert(data_path="location",frame=1)
cam.keyframe_insert(data_path="rotation_euler",frame=1)
cam.location=(6,-12,8)
aim(cam,(0,0.5,2.0))
cam.keyframe_insert(data_path="location",frame=96)
cam.keyframe_insert(data_path="rotation_euler",frame=96)
for fc in cam.animation_data.action.fcurves:
    for keyframe in fc.keyframe_points: keyframe.interpolation="BEZIER"

scene=bpy.context.scene
scene.frame_start=1; scene.frame_end=96; scene.render.fps=24
scene.render.resolution_x=960; scene.render.resolution_y=540; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="FFMPEG"
scene.render.ffmpeg.format="MPEG4"; scene.render.ffmpeg.codec="H264"
scene.render.filepath="//sabr-opening-preview.mp4"
scene.render.engine="BLENDER_EEVEE_NEXT"
scene.render.image_settings.color_mode="RGB"
scene.view_settings.view_transform="AgX"
scene.camera.data.lens=38
scene.render.film_transparent=False
scene.frame_set(1)
# Set a clean camera viewport for reproducible rendering.
bpy.ops.wm.save_as_mainfile(filepath="//sabr-opening-preview.blend")
bpy.ops.render.render(animation=True)
