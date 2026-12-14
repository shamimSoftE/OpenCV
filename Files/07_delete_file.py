import os
# os.remove('files/demo copy.txt') // need to verify if file exist or not
if os.path.exists('files/test copy.txt'):
 os.remove('files/test copy.txt')
 print("File deleted")
else:
    print("The file does not exist")
    

