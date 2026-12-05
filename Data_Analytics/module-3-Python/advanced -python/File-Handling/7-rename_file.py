import os 
path="tuple.txt"
try:
    os.rename(path, "tuple_examples_list_data.txt")
    print("renamed file successfully")
    
except FileNotFoundError:
    print("file not found")
except PermissionError:
    print("denied permission")
    