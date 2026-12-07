import sys
import os

project_path = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, project_path)

import importlib
import stepit_animate

importlib.invalidate_caches() # refresh le check des modules pour mieux reload nos fichiers

importlib.reload(stepit_animate) # reload my_animator

from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFormLayout, QPushButton, QMessageBox, QGroupBox, QSpinBox
from PySide6.QtCore import Qt
import maya.cmds as cmds

import maya.OpenMayaUI as omui
from shiboken6 import wrapInstance

def maya_main_window():
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QWidget)

class StepItWindow(QWidget):
    def __init__(self): # Constructeur
        super().__init__(maya_main_window()) # Constructeur QWidget
        self.setWindowFlags(Qt.Window)
        self.setWindowTitle("Step It")
        self.setFixedWidth(400)
        self.create_ui()
 
    def create_ui(self):
        layout = QVBoxLayout(self)

        range_group = QGroupBox("Range of application")
        range_layout = QHBoxLayout(self)
        range_group.setLayout(range_layout)

        label = QLabel("Hit that button !")
        layout.addWidget(label)

        global step_spin
        step_spin = QSpinBox(self)
        step_spin.setRange(2, 10)
        step_spin.setValue(2)
        layout.addWidget(step_spin)

        global start_frame_spin
        start_frame_spin = QSpinBox(self)
        start_frame_spin.setRange(1, 1000000)
        start_frame_spin.setValue(1)
        range_layout.addWidget(start_frame_spin)

        layout.addWidget(range_layout)

        global end_frame_spin
        end_frame_spin = QSpinBox(self)
        end_frame_spin.setRange(1, 1000000)
        end_frame_spin.setValue(1)
        range_layout.addWidget(end_frame_spin)
 
        button = QPushButton(self)
        button.setText("Apply Step")
        layout.addWidget(button)
        button.clicked.connect(self.on_click)

    def on_click(self):
        cmds.undoInfo(closeChunk=True) ## on le close au debut pour si jamais on refresh le script et que le close ne sest pas fait (garantit que le ctrl-z marche)
        cmds.undoInfo(openChunk=True) ## debut du ctrl z
        print("click")

        stepit_animate.apply_animation()

        cmds.undoInfo(closeChunk=True) ## fin du ctrl z

def main():
    global widget
    try:
        widget.close()
    except Exception:
        pass
    widget = StepItWindow()
    widget.show()
 
main()