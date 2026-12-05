file=open("employee_data.xls","w")
if file.mode=="w":
    txt1="Employee data is stored in excel file format.\n"
    txt2="Employee data is stored in excel file format.\n"
    print(file.write(txt1))
    print(file.write(txt2))
    