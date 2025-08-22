import os
import shutil

def organize_files(directory):
    for filename in os.listdir(directory):
        if os.path.isfile(os.path.join(directory, filename)):
            file_extension = filename.split('.')[-1]
            folder_name = os.path.join(directory, file_extension)

            if not os.path.exists(folder_name):
                os.makedirs(folder_name)

            shutil.move(os.path.join(directory, filename), os.path.join(folder_name, filename))

if __name__ == "__main__":
    directory_to_organize = "/home/ved/automation"  # Update this path
    organize_files(directory_to_organize)

