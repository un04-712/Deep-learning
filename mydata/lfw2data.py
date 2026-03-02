import os
import shutil
files = os.listdir("./lfw")
abs_file = os.path.abspath("./lfw")

for file in files:
    file_path = os.path.join(abs_file,file)
    if os.path.isdir(file_path):
        ImgFiles = os.listdir(file_path)
        for image in ImgFiles:
            shutil.copy(os.path.join(file_path,image),"../data")
            print(f"{os.path.join(file_path,image)}复制成功")











