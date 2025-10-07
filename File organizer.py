import os
import shutil
def organize_folder(folder_path):
    file_types = {
        'Images' : ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
        'Documents' : ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx'],
        'Audio' : ['.mp3', '.wav', '.aac', '.flac'],
        'Videos' : ['.mp4', '.mkv', '.mov', '.avi'],
        'Archieves': ['.zip', '.rar', '.tar', '.gz', '.7z'],
        'Scripts' : ['.py', '.js', '.c', '.html', '.cpp', '.java', '.css', '.rb', '.php', '.go', '.rs', '.ts', '.swift', '.sh', '.pl']
    }



    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            file_ext = os.path.splitext(filename)[1]
            for folder, extensions in file_types.items():
                if file_ext.lower() in extensions:
                    target_folder = os.path.join(folder_path , folder)
                    os.makedirs(target_folder , exist_ok=True)
                    shutil.move(file_path , os.path.join(target_folder , filename))
                    break


organize_folder("/Path/to/your/folder")
