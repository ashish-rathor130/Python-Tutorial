
" LIST , TUPLES , DICTIONARY, SET ,STRING"

# all funciton with list
"append , len, count , insert , pop, remove , index, split,join,clear,extend,sort,copy"
" we can also concatenate the list "

"this is concatenation of a list"
# ls1 = [1,2,3,4]
# ls2 = [5,6,7,8]
# ls3 = ls1+ls2
# print(ls3)

"first sorting method"
# ls = "ashish  nitin vijay dushyant abhishek".split()
# ls.sort()
# print(ls)
"second sorting method"
# sorted_ls = sorted(ls)
# print(sorted_ls)

" for inserting the same value in list for multple times"
# ls = ["ashsih"]*5
# print(ls)

# ls = "ashish nitin vijay dushyant".split()
# ori_ls = ls
# copy_ls = ls.copy()
# print(f"ori_ls :{ori_ls}")
# copy_ls[0] ="ankur"
# print(copy_ls)

"tuples : tuple is collection of multple data types it is ordered ,immutable and can hold duplicate values"

# tup = ("ashish","nitin","vijay","dushyant")
# tup1 = "ashish","nitin","vijay","dushyanyt"
# tup2= ("ashish")
# tup3= ("ashish",)

# print(type(tup),type(tup1),type(tup2),type(tup3))

"tuple vs list in tuple the value cant not be change"

# import sys

# mytuple = ("ashish","nitin","vijay","dushyant")
# mylist = ["ashish","nitin","vijay","dushyant"]
# print(f"size of mytuple: {sys.getsizeof(mytuple)}")
# print(f"size of mylist: {sys.getsizeof(mylist)}")

# cvt_tupple = ("ashish","nitin","vijay","dushyant")
# cvt_list = list(cvt_tupple)
# print(type(cvt_list))

"dictionary it is a collection of key value paires unordered mutable"

# mydic = {
#     "name":"ashish nitin vijay dushyant".split()
#     ,"branch":["btech"]*4,
#     "roll no":["na"]*4
# }

# print(f"all_keys:{mydic.keys()} all_values:{mydic.values()}")


"create an own exception and raise the exception"

# we can also create exception or raise exception 

# class to_high_value(Exception):
#     pass
# class to_small_value(Exception):
#     def __init__(self,message,value):
#         self.mess = message,
#         self.value = value

# def test_error(value):
#     if value >100:
#         raise to_high_value("this is so large value",value)
#     if value <100:
#         raise to_small_value("this is so small value",value)

# try:
#     test_error(20)
# except to_small_value as e:
#     print(e.mess,e.value)
# except to_high_value as e:
#     print(e)


# class Parent():
#     def __init__(self,name,branch):
#         self.name = name,
#         self.branch = branch
#         print(f"Name : {self.name} Branch: {self.branch}")
        

# class student(Parent):
#     pass



# Loggin

# import logging

# logging.basicConfig(level=logging.DEBUG,format = '%(asctime)s - %(name)s - %(levelname)s %(message)s',datefmt="%d/%m/%Y %H:%M:%S")
# logging.basicConfig(level=logging.DEBUG,format='%(asctime)s %(name)s %(levelname)s %(message)s', datefmt='%d-%m-%Y %H:%M:%S')

# logging.warning("this is a warning message")
# logging.critical(" this is a critical message")
# logging.info("this is a information message")
# logging.debug("this is a debugging message")
# logging.error("this is an error message")

# import helper


'arbitrary arguments: *args'

# def student(*studs):
#     for i in studs:
#         print("student " +i)

# student("ashish ","nitin ","vijay" ,"dushyant")
 

"arbitrary keyword arguments: **kwargs"

# def kwargs(**kid):
#     print(kid['lastname'])

# kwargs(fname = "ashish",lastname = "rathor")



# while True:
#     num = int(input("Enter the number:"))
#     fact = 1
#     for i in range(num):
#         fact = fact*(num-i)
        
#     print(f"factorial of {num} : {fact}")
    
#     num = input("Find again ? (yes / no):")
#     if num.lower() == "no":
#         print("good bye!")
#         break
#     else:
#         continue


# import json 

# pythonObj = {"name":"ashish","age":19,"male":True,"branch":"ai&ml","core":{"cs":"student","ai":"student"}}
# print(type(pythonObj))

# jsonFormat = json.dumps(pythonObj,indent=4)
# print(jsonFormat)
# print(type(jsonFormat))

# with open('jsonFormat.json','w') as file:
#     json.dump(pythonObj,file,indent = 4)


# po  =  json.loads(jsonFormat)
# print(po)


# import traceback
# l = [1,2,3,4]
# try:
#     a = l[8]
#     print(a)
# except:
#     print("Error is %s"%traceback.format_exc())


"creating a simple decorator "

# def start_end_decorator(greet):
#     def wrapper():
#         print("<=====This is the starting=====>...")
#         greet()
#         print("<=====This is the ending section=====>...")
#     return wrapper

# @start_end_decorator
# def greeting():
#     print("welcome to the function decorator")

# greeting()

"creating the decorator with passing the arguments"

# def greeting_decorator(name):
#     def wrapper(*args,**kwargs):
#         print("<=======Start======>")
#         name(*args,**kwargs)
#         print("<=======End======>")
#     return wrapper

# @greeting_decorator
# def greet(s_name):
#     print("Welcome :"+s_name)
    
# greet("Ashish")

" decoratro with itteration"

# import functools 

# def userDecorator(userFunc):
#     @functools.wraps(userFunc)
#     def wrapper(name,ntime):
#         print("Starting...")
#         for _ in range(ntime):
#             userFunc(name,_+1)
#         print("Ending...")
#     return wrapper 

# @userDecorator
# def greeting(name,n_time):
#     print("welcome {} :{} ".format(name,n_time))
    
# greeting("Ashish",5)

"functools: reduce, wraps, namedtuple"
"itertools: accumulate, combinations,groupby,permutations,count,cycle,repeat"

# from collections import namedtuple
# from functools import namedtuple

# nt = namedtuple("Point",["x",'y'])
# pt = nt(x = 29,y = 29)
# print(pt)
# st = pt[0]+pt[0]
# print(st)

# from functools import reduce
# myls = [1,2,3,4,5]
# fact = reduce(lambda x,y:x*y,myls)
# print("Multplicaton list Elements:",fact)

# Accumulate

from itertools import accumulate,combinations,product,groupby

# myls = [1,2,3,4,5]
# acc = accumulate(myls,lambda x,y:x+y)
# print(list(acc))

# a = "ashish"
# com = combinations(a, r=4)
# print(list(com))

# a = ('a','b')
# b = ('c','d')
# prod = product(a,b)
# print(len(list(prod)))


# myls = [1,2,3,4,5,6]
# gb = groupby(myls,key = lambda x: x>2)

# for key,values in gb:
#     print(key, list(values))

# from itertools import groupby

# name = [
#     {"name":"ashish","age":20},
#     {"name":"ashish","age":10},
#     {"name":"ashish","age":16},
#     {"name":"ashish","age":16}
# ]

# gf = groupby(name,key = lambda x:x['age'])

# for key, value in gf:
#     print(key, list(value))

"nested decorator"
# import functools 

# def greetingDecorator(func):
#     @functools.wraps(func)
#     def wrapper(*args,**kwargs):
#         print("Starting...")
#         func(*args,**kwargs)
#         print("Ending...")
        
#     return wrapper

# def showClassName(func):
#     @functools.wraps(func)
#     def wrapper(*args,**kwargs):
#         print("starting... ",func.__name__)
#         func(*args,**kwargs)
#         print("welcome...")
#     return wrapper


        
# @showClassName
# @greetingDecorator
# def greeting(name):
#     print("welcome ! ",name)
    
# greeting("ashish")

'class decorator'

# class mydecorator:
#     def __init__(self, func):
#         self.func = func 
#         self.n_call = 0
        
#     def __call__(self,*args,**kwargs):
#         self.n_call +=1 
#         print(f"It is executed {self.n_call} times")
#         return self.func(*args,**kwargs)    

# @mydecorator
# def say_hello(name):
#     print(f"Hello {name}")

# say_hello("ashish")

"generator"

'fibbonaci '

# def fibbonace(n_num):
#     a,b = 0,1
#     while a<n_num:
#         yield a 
#         a,b = b,a+b

# fib = fibbonace(10)
# print(list(fib))


# def evenNum(num):
#     n = 0
#     while n<num:
#         yield n 
#         n += 1
        
# a = evenNum(6)
# print(list(a))




from threading import Thread
from queue import Queue

def workers(numbers):
    for   i in numbers:
        i +=1
    
    

if __name__ == "__main__":
    
    q = Queue()
    num_range = 10
    
    for i in range(num_range):
        t1 = Thread(target=workers, args=(num_range,))    
        
        t1.start()
        t1.join()
        
    for i in range(1,20):
        q.put(i)
    
    print("ending...")
