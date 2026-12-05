import json
file=open("student.json","r")
if file.mode=="r":
    data=json.load(file)
    print(data)
    print("Name of students",data["name"])
    print("Age of students",data["age"])