# what is file handling in python ?

1. file handling is used to refers to the process of reading file or writing on file there we used file handling

2. it allows you to interact with files on your computer, enabling you to stored and retrieve data persistently


3. file handling is used to read | write | data to files , which can be useful for tasks such as logging data storage and confgiuration managements

4. file handling is used to read | write on text files , binary files , csv , excels files data read and write via file handling in python

5. python provides some inbuilt function used in file handling that can be easy to work with files to write | generate or create a files  

# function used in file handling in python ...

- **open() :** open a file and return a file object
- **read() :** read the content of a file 
- **write():** write data to a file 
- **close():** close a open file
- **with** is a statements used in file handling that can be automatically close the file after there suits finished
- **seek():** move the file pointer to a specific position in the file 
- **tell():** Returns the current position of the file pointer
- **flush():** flushes the internal buffer that can be all data write on file

- **readline()**:

- **readlines()**:

- **writelines()**:

- **truncate()**:

- **os.remove()**: delete a file from file systems
 
- **os.rename()**: rename a file from the file systems
 
- **os.path.direname()**:returns a directory name of a file 


# file handling used some mode to read | write | append data on file

**mode in file handling**

- **r**: read mode is used to open file and read content if file does not exist can not create a new file.


- **r+**: read and write mode is used to open file and read | write content if file does not exist can not create a new file.


- **w**: write mode is used to open file and used for writing mode or   content if file does not exist create a new file.


- **w+**: write and read  mode is used to open file for both writing | reading if file does not exist can not create a new file.



- **a**: append mode is used to open file and used for append data or  content if file does not exist create a new file.


- **a+**: append and read mode  mode is used to open file for both append and read  if file does not exist can not create a new file.