import maya.cmds as cmds
import maya.mel as mel


'''
select faces and creat rivet on faces om polygon
'''
# Get the selected faces
selection = cmds.ls(selection=True)
if not selection:
    raise RuntimeError("Please select at least one face")

# Iterate over the selected faces
for face in selection:
    # Get the edges of the selected face
    edges = cmds.polyListComponentConversion(face, fromFace=True, toEdge=True)
    if not edges:
        continue  # Skip this face if it has no edges

    # Convert edges to a list of edge names
    edge_names = cmds.ls(edges, flatten=True)

    # Select the first two edges
    if len(edge_names) >= 2:
        cmds.select(edge_names[0:2])

        # Apply the "rivet" command to the selected edges
        mel.eval("rivet")

    else:
        continue  # Skip this face if it has fewer than two edges



# Get all the locator names in the scene that start with "rivet"
locator_names = cmds.ls("rivet*", type="locator")

# Loop through each locator and rename it
for i, locator_name in enumerate(locator_names):
    # Get the transform node of the locator
    transform_node = cmds.listRelatives(locator_name, parent=True, fullPath=True)[0]

    # Make sure the node is a transform node before renaming
    if cmds.nodeType(transform_node) == "transform":
        # Rename the locator with a padded number
        new_name = f"locator_{i+1:02d}"
        cmds.rename(transform_node, new_name)
        print(f"Renamed '{transform_node}' to '{new_name}'")
    else:
        print(f"Skipping '{locator_name}' because it is not a transform node")



