with open("tuple.txt","w") as file:
    if file.mode=="w":
        txt1="tuple is immutable and it is used as data structures in python.\n"
        txt2="tuple is defined inside of python in () bracket"
        print(file.write(txt1))
        print(file.write(txt2))
        