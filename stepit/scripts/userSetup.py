from maya import cmds

def _init_stepit():
    from stepit import shelf
    shelf.create_shelf()

if not cmds.about(batch=True):
    cmds.evalDeferred(_init_stepit)