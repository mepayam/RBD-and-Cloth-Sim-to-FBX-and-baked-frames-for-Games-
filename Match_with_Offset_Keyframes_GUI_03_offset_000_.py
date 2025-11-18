import maya.cmds as cmds

'''
GUI
position matche of joint to locators based on same name and key frames 
it does consider offseet of upper groups _ with Offset on 0 0 0
'''

def match_joints_to_locators(start_frame, end_frame, selected_joints, selected_locators):
    # Set the prefix for the locator names
    locator_prefix = "locator_"
    # Create a dictionary to store the locators
    locators = {}
    # Loop through the selected transforms and store the locators
    for locator in selected_locators:
        if locator.startswith(locator_prefix):
            # Get the corresponding joint based on the naming convention
            joint_name = "KK_" + locator[len(locator_prefix):]
            if cmds.objExists(joint_name):
                locators[joint_name] = locator

    # Get the position of the locators at frame 1
    locator_pos_at_frame_1 = {}
    cmds.currentTime(1, edit=True)
    for joint_name, locator_name in locators.items():
        locator_pos_at_frame_1[joint_name] = cmds.xform(locator_name, query=True, worldSpace=True, translation=True)

    # Loop through the frames
    for frame in range(start_frame, end_frame+1):
        # Set the current frame
        cmds.currentTime(frame, edit=True)

        # Loop through the locators and joints and match their positions and rotations
        for joint_name, locator_name in locators.items():
            if cmds.objExists(locator_name):
                # Get the position and rotation of the locator
                locator_pos = cmds.xform(locator_name, query=True, worldSpace=True, translation=True)
                locator_rot = cmds.xform(locator_name, query=True, worldSpace=True, rotation=True)

                # Subtract the position of the locator at frame 1 from the current position of the locator
                joint_pos = [locator_pos[i] - locator_pos_at_frame_1[joint_name][i] for i in range(3)]

                # Match the position and rotation of the joint to the locator
                cmds.xform(joint_name, worldSpace=True, translation=joint_pos)
                cmds.xform(joint_name, worldSpace=True, rotation=locator_rot)

                # Set keyframes for the position and rotation of the joint
                cmds.setKeyframe(joint_name, attribute="translate")
                cmds.setKeyframe(joint_name, attribute="rotate")

def match_joints_to_locators_UI():

    # Check if the window exists
    if cmds.window("Match Joints to Locators", exists=True):
        cmds.deleteUI("Match Joints to Locators")

    # Create the UI window
    window = cmds.window(title="Match Joints to Locators", widthHeight=(300, 350))
    cmds.columnLayout(adjustableColumn=True)

    # Add a frame range section
    cmds.separator(height=10, style="none")
    cmds.text(label="Frame Range")
    cmds.separator(height=5, style="none")
    frame_start = cmds.intFieldGrp(label="Start Frame", value1=1)
    frame_end = cmds.intFieldGrp(label="End Frame", value1=10)

    # Add a joint selection button section
    cmds.separator(height=10, style="none")
    cmds.text(label="Select Joints")
    cmds.separator(height=5, style="none")
    joint_selection_text = cmds.textScrollList(numberOfRows=4, allowMultiSelection=True)
    cmds.button(label="Select Joints", command=lambda *args: select_joints(joint_selection_text), width=100)

    def select_joints(joint_selection_text):
        selected_joints = cmds.ls(selection=True, type="transform")
        cmds.textScrollList(joint_selection_text, edit=True, removeAll=True)
        cmds.textScrollList(joint_selection_text, edit=True, append=selected_joints)
        cmds.select(selected_joints, replace=True)

    # Add a locator selection button section
    cmds.separator(height=10, style="none")
    cmds.text(label="Select Locators")
    cmds.separator(height=5, style="none")
    locator_selection_text = cmds.textScrollList(numberOfRows=4, allowMultiSelection=True)
    cmds.button(label="Select Locators", command=lambda *args: select_locators(locator_selection_text), width=100)

    def select_locators(locator_selection_text):
        selected_locators = cmds.ls(selection=True, type="transform")
        cmds.textScrollList(locator_selection_text, edit=True, removeAll=True)
        cmds.textScrollList(locator_selection_text, edit=True, append=selected_locators)
        cmds.select(selected_locators, replace=True)

    # Add a button to run the script
    cmds.separator(height=10, style="none")
    cmds.button(label="Match Joints to Locators", command=lambda *args: match_joints_to_locators(cmds.intFieldGrp(frame_start, query=True, value1=True), cmds.intFieldGrp(frame_end, query=True, value1=True), cmds.ls(selection=True, type="transform"), cmds.ls(selection=True, type="transform")))

    # Show the UI window
    cmds.showWindow(window)

match_joints_to_locators_UI()

