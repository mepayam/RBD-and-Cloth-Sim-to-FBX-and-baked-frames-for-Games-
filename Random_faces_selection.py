import maya.cmds as cmds
import random

def select_random_faces(num_faces):
    # Get the selected polygon object
    selection = cmds.ls(selection=True)
    if not selection:
        raise RuntimeError("Please select a polygon object")

    poly_obj = selection[0]

    # Get the total number of faces in the polygon object
    max_faces = cmds.polyEvaluate(poly_obj, face=True)

    if num_faces > max_faces:
        raise RuntimeError(f"Selected number of faces ({num_faces}) exceeds maximum faces ({max_faces}) in the object.")

    # Select random faces
    selected_faces = []
    while len(selected_faces) < num_faces:
        face_index = random.randint(0, max_faces-1)
        if face_index not in selected_faces:
            selected_faces.append(face_index)

    # Select the random faces
    face_names = [poly_obj + ".f[" + str(face_index) + "]" for face_index in selected_faces]
    cmds.select(face_names)

def select_random_faces_UI():
    # Create a window with a text field and a button
    window = cmds.window(title="Select Random Faces", widthHeight=(300, 100))
    cmds.columnLayout(adjustableColumn=True)
    cmds.text(label="Enter number of faces to select:")
    num_faces_field = cmds.intField(minValue=1, value=10)
    cmds.button(label="Select Faces", command=lambda *args: select_random_faces(cmds.intField(num_faces_field, q=True, value=True)))
    cmds.showWindow(window)

select_random_faces_UI()
