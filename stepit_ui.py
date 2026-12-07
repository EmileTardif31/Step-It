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
        self.setFixedWidth(250)
        self.create_ui()
        self.connect_playback_time_changed()

    def connect_playback_time_changed(self):
        playback_changed_event = "playbackRangeChanged"
        self.playback_job = cmds.scriptJob(event=[playback_changed_event, self.update_playback_range])
 
    def create_ui(self):
        layout = QVBoxLayout(self)

        range_group = QGroupBox("Range of application")
        range_layout = QHBoxLayout(self)
        range_group.setLayout(range_layout)

        label = QLabel("Frame Step")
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

        layout.addWidget(range_group)

        global end_frame_spin
        end_frame_spin = QSpinBox(self)
        end_frame_spin.setRange(1, 1000000)
        end_frame_spin.setValue(100)
        range_layout.addWidget(end_frame_spin)

        button_apply = QPushButton(self)
        button_apply.setText("Apply Step")
        layout.addWidget(button_apply)
        button_apply.clicked.connect(self.on_click)

    def update_playback_range(self):

        start = cmds.playbackOptions(query=True, minTime=True)
        end = cmds.playbackOptions(query=True, maxTime=True)

        start_frame_spin.setRange(int(start), int(end))
        end_frame_spin.setRange(int(start), int(end))

        if start >= start_frame_spin.value() :
            start_frame_spin.setValue(int(start))

        if end <= end_frame_spin.value() :    
            end_frame_spin.setValue(int(end))

    def on_click(self):
        stepit_animate.apply_animation(step_spin.value(), start_frame_spin.value(), end_frame_spin.value())

    def closeEvent(self, event):
        if cmds.scriptJob(exists=self.playback_job):
            cmds.scriptJob(kill=self.playback_job, force=True)
        super().closeEvent(event)



def main():
    global widget
    try:
        widget.close()
    except Exception:
        pass
    widget = StepItWindow()
    widget.show()
 
main()