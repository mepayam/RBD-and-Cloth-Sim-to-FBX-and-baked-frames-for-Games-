import maya.cmds as cmds

# List all objects of type "transform" in the scene
transforms = cmds.ls(type="parentConstraint")

# Select only the transforms whose names start with "K_"
KK_transforms = [tform for tform in transforms if tform.startswith("K_")]
cmds.select(KK_transforms)



#############################################

import maya.cmds as cmds

# List all objects of type "transform" in the scene whose names start with "K_"
transforms = cmds.ls("K_*", type="parentConstraint")

# Loop through all the selected transforms and set any attribute that starts with "joint" to 0
for tform in transforms:
    attrs = cmds.listAttr(tform, keyable=True)  # list all keyable attributes for the transform
    for attr in attrs:
        if attr.startswith("joint"):  # check if attribute name starts with "joint"
            cmds.setAttr("{0}.{1}".format(tform, attr), 0)  # set attribute value to 0