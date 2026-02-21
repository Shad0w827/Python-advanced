#File handling

#OS :- module of python that provides functions to interact with the operating system.
#          (file paths, directory structures,etc)
#Shutil :- offer higher level file operations(e.g moving,copying   )

# import os
# print(os.listdir())
# os.rename("day7hw.py","Daysevenhw.py")  
# os.makedirs("myfolder")
# 

# shutil.move("e.txt","myfolder/e.txt")
# shutil.copy("e.txt","myfolder/e.txt")
# shutil.rmtree("myfolder")

import os
import shutil
files = [f for f in os.listdir() if os.path.isfile(f)]
for file in files:
    ext = file.split('.')[-1]
    folder_name = ext.upper()+"_Files"
    if not os.path.exists (folder_name):
        os.makedirs(folder_name)
    shutil.move(file,folder_name)