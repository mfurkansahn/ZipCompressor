import zipfile
import pathlib


def make_archive(filepaths, destination_folder):
    dest_path = pathlib.Path(destination_folder, "compressed.zip")
    with zipfile.ZipFile(dest_path, "w") as archive:
        for filepath in filepaths:
            filepath = pathlib.Path(filepath)
            archive.write(filepath, arcname=filepath.name)


if __name__ == '__main__':
    make_archive(filepaths=["gui.py", "zip_creator.py"], destination_folder="dest")