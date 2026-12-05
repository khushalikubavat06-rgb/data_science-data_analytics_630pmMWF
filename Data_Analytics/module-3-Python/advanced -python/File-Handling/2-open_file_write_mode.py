# defined a file
file=open("list.txt", "w")
if file:
    print("file opened successfully")
else:
    print("file foes not opened successfully")
print(file.mode)

file.close()