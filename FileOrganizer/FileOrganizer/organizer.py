import os
import shutil

# path of your Download Folder
DOWNLOAD_PATH = r"C:\Users\DHRUVIL\Downloads"

#File type mapping
files_types = {
    "Images" : [".jpg", ".jpeg", ".png"],
    "Documents" : [".pdf", ".pptx", ".txt"]
}

def organize_folder(path):
    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        # Skip Folders
        if os.path.isdir(file_path):
            continue

        #Get File extensions
        _,ext = os.path.splitext(file)

        for folder, extensions in files_types.items():
            if ext.lower() in extensions:
                folder_path = os.path.join(path, folder)

                # Create folder if not exits
                if not os.path.exists(folder_path):
                     os.makedirs(folder_path)

                # Move file
                shutil.move(file_path, os.path.join(folder_path, file))
                print(f"Moved {file} to {folder}")
                break

organize_folder(DOWNLOAD_PATH)