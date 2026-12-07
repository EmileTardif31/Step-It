from maya import cmds
from maya import mel


def create_shelf():
    shelf_name = "Step It"
    top_shelf = mel.eval("$tmp = $gShelfTopLevel")

    if cmds.shelfLayout(shelf_name, exists=True):
        buttons = cmds.shelfLayout(shelf_name, query=True, childArray=True) or []
        for button in buttons:
            cmds.deleteUI(button)
    else:
        cmds.shelfLayout(shelf_name, parent=top_shelf)

    cmds.shelfButton(
        parent=shelf_name,
        label="Step It",
        annotation="Ouvrir Step It Tool",
        image1="stepit.png",
        imageOverlayLabel="StepIt",
        command="import stepit.main; stepit.main.show()",
        sourceType="python",
    )