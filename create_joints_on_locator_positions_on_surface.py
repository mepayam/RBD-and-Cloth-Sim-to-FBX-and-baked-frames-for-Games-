import maya.cmds as cmds



'''
create joints on locator positions with same prefix
'''
# Select all locators in the scene whose names start with "rivet"
locator_names = cmds.ls('locator_*', type='transform')

if not locator_names:
    raise RuntimeError("No locators found with names starting with 'rivet'")

num_locators = len(locator_names)
print(f"Found {num_locators} locators")

# Create joints based on the number of locators
for i in range(num_locators):
    joint_name = f"J_{i+1:02d}"
    cmds.joint(name=joint_name)
    print(f"Created joint '{joint_name}'")

# Match the position of each joint to the corresponding locator
for i, locator_name in enumerate(locator_names):
    joint_name = f"J_{i+1:02d}"
    cmds.matchTransform(joint_name, locator_name)
    print(f"Matched position of joint '{joint_name}' to locator '{locator_name}'")


# Select all joints and make them unparent
joint_names = cmds.ls('J_*', type='joint')
if joint_names:
    cmds.select(joint_names)
    cmds.parent(w=True)
    print("Unparented all joints")
else:
    print("No joints found in the scene")

# Rename all joints that start with "J_" to "J_*"
joint_names = cmds.ls("J_*", type="joint")
if joint_names:
    for i, joint_name in enumerate(joint_names):
        new_name = f"J_{i+1:02d}"
        cmds.rename(joint_name, new_name)
        print(f"Renamed joint '{joint_name}' to '{new_name}'")
else:
    print("No joints found in the scene that start with 'J_'")
