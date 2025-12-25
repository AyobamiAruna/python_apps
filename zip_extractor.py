import FreeSimpleGUI as sg
from zip_extractor_backend import extract_archive

sg.theme('DarkBlue')

label1 = sg.Text("select archive.")
input1 = sg.Input()
choose_button1 = sg.FileBrowse("choose", key="archive")

label2 = sg.Text("select archive.")
input2 = sg.Input()
choose_button2 = sg.FolderBrowse("choose", key="folder")

extract_button = sg.Button("extract", key="extract")
output_label = sg.Text(key="output", text_color="green")

window = sg.Window("Archive Extractor",
                   layout=[[label1, input1, choose_button1],
                           [label2, input2, choose_button2],
                           [extract_button,output_label]])

while True:
    event, values = window.read()
    print(event, values)
    archivepath = values["archive"]
    des_dir = values["folder"]
    extract_archive(archivepath, des_dir)
    window["output"].update(value="Extraction Complete")

window.close()