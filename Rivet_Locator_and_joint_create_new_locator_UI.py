import maya.cmds as cmds
'''
create single locators from joint and rivet on joint position , following rivet locator 
'''
# Define the function that runs the script
def run_script(joint_sel, locator_sel):
    # Get the position and rotation of the joint
    joint_position = cmds.xform(joint_sel, query=True, translation=True, worldSpace=True)
    joint_rotation = cmds.xform(joint_sel, query=True, rotation=True, worldSpace=True)

    # Create a poly plane with width and height subdivisions of 1
    my_plane = cmds.polyPlane(width=1, height=1, subdivisionsWidth=1, subdivisionsHeight=1)[0]

    # Set the position and rotation of the plane to match the joint
    cmds.xform(my_plane, translation=joint_position, rotation=joint_rotation, worldSpace=True)

    cmds.select(my_plane)

    # Get the name of the poly plane
    cmds.select(my_plane + ".f[0]")
    selected_face = cmds.ls(selection=True)[0]

    # Create a locator at the origin
    locator = cmds.spaceLocator()[0]

    cmds.select(selected_face)
    cmds.select(locator, add=True)
    
    # Constraint the locator to the poly plane and the plane to the locator
    cmds.pointOnPolyConstraint(my_plane, locator, maintainOffset=False, weight=1)
    cmds.parentConstraint(locator_sel, my_plane, maintainOffset=True, weight=1)
        
    # Hide the poly plane
    cmds.hide(my_plane)

# Define the function that creates the UI
def create_ui():
    # Create a window and a layout for the UI
    window_name = "Locator In Joint Position"
    if cmds.window(window_name, exists=True):
        cmds.deleteUI(window_name)
    window = cmds.window(window_name)
    layout = cmds.columnLayout()
    cmds.columnLayout(adjustableColumn=True)
    # Create buttons for selecting the joint and locator
    cmds.button(label="Select Joint", command=lambda *args: select_joint())
    cmds.button(label="Select Locator", command=lambda *args: select_locator())

    # Define the functions that get called when the buttons are clicked
    def select_joint():
        global joint_sel
        joint_sel = cmds.ls(selection=True, type="joint")
        if joint_sel:
            cmds.text(joint_text, edit=True, label="Selected Joint: " + joint_sel[0])
        else:
            cmds.warning("Please select a joint.")
            
    def select_locator():
        global locator_sel
        locator_sel = cmds.ls(selection=True, type="transform")
        if locator_sel:
            cmds.text(locator_text, edit=True, label="Selected Locator: " + locator_sel[0])
        else:
            cmds.warning("Please select a locator.")

    # Create a button for running the script
    run_button = cmds.button(label="Run Script", command=lambda *args: run_script(joint_sel[0], locator_sel[0]), bgc=(0.1, 0.5, 0.1))

    # Create text labels for displaying the selected joint and locator
    joint_text = cmds.text(label="Selected Joint: ")
    locator_text = cmds.text(label="Selected Locator: ")

    # Show the UI
    cmds.showWindow(window)

# Call the function that creates the UI
create_ui()
