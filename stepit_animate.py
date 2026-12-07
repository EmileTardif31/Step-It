import maya.cmds as cmds

g_backup = False
g_og_animation_keys = {}
g_stepped_animation = {}
selected_objects = cmds.ls(selection=True, objectsOnly=True) # array

def apply_animation(step, step_start, step_finish):

    if not selected_objects:
        cmds.warning("No selected object")
        return

    global obj_selected
    obj_selected = selected_objects[0]

    cmds.undoInfo(openChunk=True, chunkName="StepAnimation")

    try:
        get_animation()
        modify_timeline(step, step_start, step_finish)
        apply_new_animation(step, step_start, step_finish)

    finally:
        cmds.undoInfo(closeChunk=True)

def modify_timeline(step, step_start, step_end):
    cmds.currentTime(step_start)

def get_animation():

    obj_attrb = cmds.listAttr(obj_selected, keyable=True) # get tous les attributs animés en tableau

    for attr in obj_attrb :
        key = obj_selected + "." + attr
        key_times = cmds.keyframe(key, query=True, timeChange=True)
        key_values = cmds.keyframe(key, query=True, valueChange=True)

        if key_times and len(key_times) >= 2 :
            g_og_animation_keys[key] = list(zip(key_times, key_values)) # on crée un dictionnaire avec les clés d'animations



def apply_new_animation(step, start_frame, end_frame):

    for key in g_og_animation_keys:
        g_stepped_animation[key] = []

        frame = start_frame

        while frame <= end_frame:
            value = cmds.getAttr(key, time=frame)
            g_stepped_animation[key].append((frame, value))
            frame += step

        if g_stepped_animation[key][-1][0] != end_frame:
            value = cmds.getAttr(key, time=end_frame)
            g_stepped_animation[key].append((end_frame, value))

    cmds.cutKey(obj_selected,time=(start_frame, end_frame) , clear=True)

    for key in g_stepped_animation:

        for frame, value in g_stepped_animation[key]:
            cmds.setKeyframe(key, time=frame, value=value)

        cmds.keyTangent(key, edit=True, time=(start_frame, end_frame), outTangentType="step")
        cmds.keyTangent(key, edit=True, time=(end_frame, end_frame), outTangentType="auto")

        