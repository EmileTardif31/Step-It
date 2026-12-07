import maya.cmds as cmds

def apply_animation(step, step_start, step_finish):

    selected_objects = cmds.ls(selection=True, objectsOnly=True) # array

    if not selected_objects:
        cmds.warning("No selected object")
        cmds.confirmDialog(title="Step It", message="No object selected!", button=["OK"], icon="warning")
        return
    
    cmds.undoInfo(openChunk=True, chunkName="StepAnimation")

    try:
        for obj in selected_objects:
            modify_timeline(step_start)
            apply_new_animation(obj, step, step_start, step_finish)

    finally:
        cmds.undoInfo(closeChunk=True)

def modify_timeline(step_start):
    cmds.currentTime(step_start)    

def apply_new_animation(obj, step, start_frame, end_frame):

    g_base_animation_keys = {}
    g_stepped_animation = {}

    # get les attributs animés de l'objet
    obj_attrb = cmds.listAttr(obj, keyable=True) # get tous les attributs animés en tableau

    # on rempli notre dictionnaire avec toutes les frames animées
    for attr in obj_attrb :
        key = obj + "." + attr
        key_times = cmds.keyframe(key, query=True, timeChange=True)
        key_values = cmds.keyframe(key, query=True, valueChange=True)

        if key_times and len(key_times) >= 2 :
            g_base_animation_keys[key] = list(zip(key_times, key_values)) # on crée un dictionnaire avec les clés d'animations

    # on se crée notre dictionnaire de clés step dans le range sélectionné
    for key in g_base_animation_keys:
        g_stepped_animation[key] = []

        frame = start_frame

        while frame <= end_frame:
            value = cmds.getAttr(key, time=frame)
            g_stepped_animation[key].append((frame, value))
            frame += step

        if g_stepped_animation[key][-1][0] != end_frame:
            value = cmds.getAttr(key, time=end_frame)
            g_stepped_animation[key].append((end_frame, value))

    # on enlève les frames à remplacer dans le range sélectionné
    cmds.cutKey(obj,time=(start_frame, end_frame) , clear=True)

    # on applique les clés d'animations stepped dans le range sélectionné
    for key in g_stepped_animation:

        for frame, value in g_stepped_animation[key]:
            cmds.setKeyframe(key, time=frame, value=value)

        cmds.keyTangent(key, edit=True, time=(start_frame, end_frame), outTangentType="step")
        cmds.keyTangent(key, edit=True, time=(end_frame, end_frame), outTangentType="auto")