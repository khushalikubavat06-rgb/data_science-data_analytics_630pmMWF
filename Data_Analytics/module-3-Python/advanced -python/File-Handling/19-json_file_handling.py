# json stands for JavaScript Object Notation. 
# json is in documentation format.
# json data is used for api calling
# json data is raw data formate.

import json
students={
    "id":1,
    "name":"khushali",
    "age":20,
    "salary":20000,
    "department":"data science",
    "skills":["python","sql","data analytics"]
}

with open("student.json","w") as file:
    json.dump(students,file,indent=4)
    print("json students api data generated successfully")
    