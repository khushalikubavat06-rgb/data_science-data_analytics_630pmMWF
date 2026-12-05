# defined a file
file=open("dictionary.txt", "r")
if file:
    print("file opened successfully")
else:
    print("file foes not opened successfully")
print(file.mode)
file.close()