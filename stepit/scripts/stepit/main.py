import sys
import os

project_path = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, project_path)

import importlib
import stepit.scripts.stepit.stepit_ui as stepit_ui

importlib.invalidate_caches() # refresh le check des modules pour mieux reload nos fichiers

importlib.reload(stepit_ui) # reload my_ui

def show():
    stepit_ui.main()
