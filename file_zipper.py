import FreeSimpleGUI as sg
from file_zipper_backend import make_archive

label1 = sg.Text("select file to compress:")
input1 = sg.Input()
choose_button1 = sg.FilesBrowse("choose file", key= "files")

label2 = sg.Text("select destination folder:")
input2 = sg.Input()
choose_button2 = sg.FolderBrowse("choose file", key= "folder")

compress_button = sg.Button('compress')
output_label = sg.Text(key= "output")

window = sg.Window("file compressor",
                   layout=[[label1, input1, choose_button1],
                           [label2, input2, choose_button2],
                           [compress_button], output_label],)


while True:
    event, values = window.read()
    print(event, values)
    filepaths = values["files"].split(";")
    folder = values["folder"]
    make_archive(filepaths, folder)
    window["output"].update(value="compression completed")


window.close()