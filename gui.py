import FreeSimpleGUI as GUI

from zip_creator import make_archive

label_Files = GUI.Text("Select files to compress: ")
input_Files = GUI.Input(key="files")
choose_button_Files = GUI.FilesBrowse("Choose", key="files")

label_Folder = GUI.Text("Select destination folder: ")
input_Folder = GUI.Input(key="folder")
choose_button_Folder = GUI.FolderBrowse("Choose", key="folder")

compress_button = GUI.Button("Compress")

output_label = GUI.Text(key="output", text_color="green")

layout = [[label_Files, input_Files , choose_button_Files],
          [label_Folder, input_Folder, choose_button_Folder],
          [compress_button, output_label]]

window = GUI.Window("File Compressor",
                layout=layout)


while True:
    event, values = window.read()
    print(event, values)

    if event == "Compress":
        if not values["files"] or not values["folder"]:
            GUI.popup("Please select files and destination folder")
            continue

    filepaths = values["files"].split(";")
    folder = values["folder"]
    make_archive(filepaths= filepaths, destination_folder= folder)
    window["output"].update(value="Compression completed")

    if event == GUI.WIN_CLOSED:
        break

window.close()



