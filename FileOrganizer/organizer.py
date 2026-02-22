import os
import shutil

DOWNLOAD_PATH = r"C:\Users\DHRUVIL\Downloads"

files_types = {
    "Images" : [".jpg", ".jpeg", ".png"],
    "Documents" : [".pdf", ".pptx", ".txt"]
}

def organize_folder(path):
    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isdir(file_path):
            continue

        _,ext = os.path.splitext(file)

        for folder, extensions in files_types.items():
            if ext.lower() in extensions:
                folder_path = os.path.join(path, folder)

                if not os.path.exists(folder_path):
                     os.makedirs(folder_path)

                shutil.move(file_path, os.path.join(folder_path, file))
                print(f"Moved {file} to {folder}")
                break

organize_folder(DOWNLOAD_PATH)