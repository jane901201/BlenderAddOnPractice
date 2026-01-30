import bpy

bpy.ops.mesh.primitive_cube_add()
so = bpy.context.active_object

so.location[0] = 0  # x
so.location[1] = 0  # y
so.location[2] = 0  # z


radians(45)
so.rotaion_euler


# bpy.context.active_object
