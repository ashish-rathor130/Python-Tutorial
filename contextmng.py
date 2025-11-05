"""Context Messanger:
    context manager are greate tools for research management they allow you to allocate and 
    release resources precisely when you want to, well known example with open statment   
"""

"Example"

# with open("contextfile.txt","w") as file:
#     file.write("This file creating with context manager....")

"this context manager structure look like this"

# file = open("contextfile.txt","w")
# try:
#     file.write("This file creating with contest manager...")
# finally:
#     file.close()


"context manager in threading"

# from threading import Thread,Lock
# lock = Lock()

# lock.acquire()
# #....
# lock.release()

# "context manager"
# with lock:
#     #....
    
"context manager in object class"

# class ManagedFile:
#     def __init__(self,filename):
#         print("init")
#         self.filename = filename

#     def __enter__(self):
#         print('enter')
#         self.file = open(self.filename,"w")
#         return self.file
    
#     def __exit__(self,exc_type,exc_value,exc_traceback):
#         if self.file:
#             self.file.close()
#         if exc_type is not None:
#             print("exception has been handled..")
#         # print("ext:",exc_type,exc_value)
#         print("exit")
#         return True
    
# with ManagedFile("notes.txt") as file:
#     print("do some stuff....")
#     file.write("created this file with context manager...")
#     file.somemethod()
# print("continuing...")

from contextlib import contextmanager

@contextmanager
def managed_file(filename):
    f = open(filename,'w')
    try:
        yield f
    finally:
        f.close
        
    
with managed_file('notes.txt') as f:
    f.write("do something do....")