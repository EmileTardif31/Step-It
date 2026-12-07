import maya.cmds as cmds

g_backup = False
g_og_animation_keys = {}
g_stepped_animation = {}

def apply_animation(step, step_start, step_finish):

    get_animation()

    modify_timeline(step, step_start, step_finish)

    apply_new_animation(step, step_start, step_finish)

def modify_timeline(step, step_start, step_end):
    cmds.currentTime(step_start)

def get_animation():

    selected_objects = cmds.ls(selection=True, objectsOnly=True) # array

    if not selected_objects:
        cmds.warning("No selected object")
    else:
        obj_selected = selected_objects[0]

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


        