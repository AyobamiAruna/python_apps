import functions

import FreeSimpleGUI

label = FreeSimpleGUI.Text('type in to_do')
input_box = FreeSimpleGUI.InputText(tooltip='enter to_do')
add_button = FreeSimpleGUI.Button('add')

window = FreeSimpleGUI.Window('My To-Do-App', layout=[[label], [input_box, add_button]])
window.read()
window.close()