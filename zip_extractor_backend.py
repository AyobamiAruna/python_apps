import zipfile

def extract_archive(archivepath, des_dir):
    with zipfile.ZipFile(archivepath, "r") as archive:
        archive.extractall(des_dir)


if "__main__" == __name__:
    extract_archive("compressed.zip", "C:\\Users\\ARUNA\\Desktop\\")