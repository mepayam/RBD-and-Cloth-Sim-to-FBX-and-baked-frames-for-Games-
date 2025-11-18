import maya.cmds as cmds

'''
rivet locator selected and skinned joint selected, 
this script create a locator in the position of joint and constraint it to rivet locator, 
'''
# Get the selected objects
selected = cmds.ls(selection=True)

# Define variables to hold the names of the joint and locator
joint_sel = ""
locator_sel = ""

# Loop through the selected objects and assign the names to the appropriate variables based on their types
for obj in selected:
    if cmds.nodeType(obj) == "joint":
        joint_sel = obj
    elif cmds.nodeType(obj) == "transform":
        locator_sel = obj

# Print the names of the joint and locator
print("Selected joint: " + joint_sel)
print("Selected locator: " + locator_sel)


selected_joint = joint_sel
selected_locator = locator_sel
# Get the position and rotation of the joint
joint_position = cmds.xform(selected_joint, query=True, translation=True, worldSpace=True)
joint_rotation = cmds.xform(selected_joint, query=True, rotation=True, worldSpace=True)

# Create a poly plane with width and height subdivisions of 1
my_plane = cmds.polyPlane(width=1, height=1, subdivisionsWidth=1, subdivisionsHeight=1)[0]

# Set the position and rotation of thqe plane to match the joint
cmds.xform(my_plane, translation=joint_position, rotation=joint_rotation, worldSpace=True)

cmds.select (my_plane)

################################
################################
# Get the name of the poly plane

cmds.select(my_plane + ".f[0]")
selected_face = cmds.ls(selection=True)[0]

# Create a locator at the origin
locator = cmds.spaceLocator()[0]

cmds.select (selected_face)
cmds.select(locator, add=True)
# constraint

cmds.pointOnPolyConstraint(my_plane,locator, mo=False, weight=1)
cmds.parentConstraint(selected_locator , my_plane, mo=True, weight=1)

# Hide the plane object
cmds.hide(my_plane)