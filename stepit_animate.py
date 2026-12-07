import maya.cmds as cmds

g_backup = False
g_og_animation_keys = {}

def apply_animation(step, step_start, step_finish):

    if g_backup != True :
        keep_og_animation()
        print("le backup se crée")
    modify_timeline(step, step_start, step_finish)

def modify_timeline(step, step_start, step_end):
    cmds.currentTime(step_start)

def keep_og_animation():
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

    g_backup = True # on note qu'on a fait un backup

def restore_animation():
    print("restore")