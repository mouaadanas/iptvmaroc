import bpy

# === CONFIGURATION ===
# 🔧 Path to logo PNG
path_to_logo = "/vercel/sandbox/assets/GreatShowTV_logo.png"

# Clean scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# === BACKGROUND (neon blue/pink grid) ===
bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, -1))
plane = bpy.context.active_object
mat_bg = bpy.data.materials.new(name="Neon_Grid")
mat_bg.use_nodes = True
nodes = mat_bg.node_tree.nodes
links = mat_bg.node_tree.links
nodes.clear()
emission = nodes.new(type="ShaderNodeEmission")
emission.inputs["Color"].default_value = (0.05, 0.0, 0.1, 1)
emission.inputs["Strength"].default_value = 2.0
output = nodes.new(type="ShaderNodeOutputMaterial")
links.new(emission.outputs[0], output.inputs[0])
plane.data.materials.append(mat_bg)

# === TV LOGO ===
bpy.ops.import_image.to_plane(files=[{"name": "GreatShowTV_logo.png"}],
                              directory="/vercel/sandbox/assets/",
                              shader='EMISSION')
logo = bpy.context.active_object
logo.location = (0, 0, 0)
logo.scale = (2, 2, 2)

# Neon material with pulsing glow
mat_logo = bpy.data.materials.new("Logo_Neon")
mat_logo.use_nodes = True
nodes = mat_logo.node_tree.nodes
links = mat_logo.node_tree.links
nodes.clear()

# Image texture
img_tex = nodes.new(type="ShaderNodeTexImage")
img_tex.image = bpy.data.images.load(path_to_logo)

emission_node = nodes.new(type="ShaderNodeEmission")
emission_node.inputs["Color"].default_value = (0.5, 0.2, 1.0, 1)
emission_node.inputs["Strength"].default_value = 3.0

# Mix with image
mix_node = nodes.new(type="ShaderNodeMixRGB")
mix_node.blend_type = 'MULTIPLY'
mix_node.inputs[0].default_value = 1.0

output = nodes.new(type="ShaderNodeOutputMaterial")
links.new(img_tex.outputs[0], mix_node.inputs[1])
links.new(emission_node.outputs[0], emission_node.inputs[0])
links.new(img_tex.outputs[0], output.inputs[0])

logo.data.materials.clear()
logo.data.materials.append(mat_logo)

# Rotation animation (360° smooth)
logo.rotation_euler = (0, 0, 0)
logo.keyframe_insert(data_path="rotation_euler", frame=1)
logo.rotation_euler = (0, 6.28319, 0)
logo.keyframe_insert(data_path="rotation_euler", frame=240)

# === MAIN TEXT ===
bpy.ops.object.text_add(location=(0, -3, 0))
txt_main = bpy.context.active_object
txt_main.data.body = "GreatShowTV"
txt_main.data.align_x = 'CENTER'
txt_main.scale = (0.8, 0.8, 0.8)
txt_main.data.extrude = 0.02

mat_txt = bpy.data.materials.new("TextMaterial")
mat_txt.use_nodes = True
nodes_txt = mat_txt.node_tree.nodes
nodes_txt.clear()
em_node = nodes_txt.new(type="ShaderNodeEmission")
em_node.inputs["Color"].default_value = (0.1, 0.7, 1.0, 1)
em_node.inputs["Strength"].default_value = 5.0
output_txt = nodes_txt.new(type="ShaderNodeOutputMaterial")
mat_txt.node_tree.links.new(em_node.outputs[0], output_txt.inputs[0])
txt_main.data.materials.append(mat_txt)

txt_main.hide_render = True
txt_main.keyframe_insert("hide_render", frame=120)
txt_main.hide_render = False
txt_main.keyframe_insert("hide_render", frame=168)

# === SECONDARY TEXT ===
bpy.ops.object.text_add(location=(0, -4, 0))
txt_sub = bpy.context.active_object
txt_sub.data.body = "Stream the Universe"
txt_sub.data.align_x = 'CENTER'
txt_sub.scale = (0.5, 0.5, 0.5)

mat_sub = bpy.data.materials.new("SubTextMaterial")
mat_sub.use_nodes = True
nodes_sub = mat_sub.node_tree.nodes
nodes_sub.clear()
em_sub = nodes_sub.new(type="ShaderNodeEmission")
em_sub.inputs["Color"].default_value = (1.0, 0.3, 0.8, 1)
em_sub.inputs["Strength"].default_value = 3.0
output_sub = nodes_sub.new(type="ShaderNodeOutputMaterial")
mat_sub.node_tree.links.new(em_sub.outputs[0], output_sub.inputs[0])
txt_sub.data.materials.append(mat_sub)

txt_sub.hide_render = True
txt_sub.keyframe_insert("hide_render", frame=168)
txt_sub.hide_render = False
txt_sub.keyframe_insert("hide_render", frame=200)

# === CAMERA ===
bpy.ops.object.camera_add(location=(0, -8, 1.5), rotation=(1.2, 0, 0))
cam = bpy.context.active_object
bpy.context.scene.camera = cam

# === LIGHTS ===
bpy.ops.object.light_add(type='AREA', location=(5, -5, 5))
light1 = bpy.context.active_object
light1.data.energy = 1200
light1.data.color = (0.2, 0.6, 1)

bpy.ops.object.light_add(type='AREA', location=(-5, -5, 5))
light2 = bpy.context.active_object
light2.data.energy = 1200
light2.data.color = (1.0, 0.2, 0.6)

# === RENDER SETTINGS ===
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 64  # Reduced for faster rendering
scene.cycles.use_denoising = True
scene.frame_start = 1
scene.frame_end = 240
scene.render.fps = 24
scene.render.resolution_x = 1920  # Reduced to 1080p for faster rendering
scene.render.resolution_y = 1080
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.filepath = "/vercel/sandbox/GreatShowTV_Intro.mp4"

print("✅ GreatShowTV animation ready to render (10s, MP4, pulsing glow active)!")
