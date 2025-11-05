"""decorator is very powerful tools in python every programmer should know it """
"there are two different decorator 1. function decorator and 2. class decorators"
"decorator : a decorator is a function that takes another function as arguments and extends the beheaviour of this function and explicitly modifying it or it allow you to additional functionality"

"this is decorator looks like"

# @mydecorator 
# def dosomething():
#     pass

"1. FUNCTION DECORATOR "

# def start_end_decorator(func):
    
#     def wrapper():
#         print("Start...")
#         func()
#         print("End...")
#     return wrapper 

# @start_end_decorator
# def print_name():
#     print("ashish")

# # print_name = start_end_decorator(print_name)  # that same this is done by decorators @start_end_decorator   
# print_name()

"if we have the some parameters in decorators"

# def add_decorator(func):
#     def wrapper(*args,**kwargs):
#         print("Before Add..")
#         result = func(*args,**kwargs)
#         print("After add")
#         return result
#     return wrapper

# @add_decorator
# def add25(x):  
#     return x+20

# result = add25(20)
# print(result)

'Function template for a good decorator'

# import functools

# def add_decorator(func):
    
#     @functools.wraps(func)
#     def wrapper(*args,**kwargs):
#         print("do something...")
#         result = func(*args,**kwargs)
#         print("do something...")
#         return result
#     return wrapper

# @add_decorator
# def add25(x):  
#     return x+20

# " here python are confused"
# print(help(add25))
# print(add25.__name__)

"MORE DECORATOR METHODS"

# import functools

# def repeat(num_times):
#     def decorator_repeat(func):
#         @functools.wraps(func)
#         def wrapper(*args,**kwargs):
#             for _ in range(num_times):
#                 result = func(*args,**kwargs)
#             return result
#         return wrapper
#     return decorator_repeat
    
    
# @repeat(num_times=3)
# def greet(name):
#     print(f"Hello {name}!")

# greet("Ashish")

"NESTED DECORATOR"
# import functools

# def start_end_decorator(func):
#     @functools.wraps(func)    
#     def wrapper(*args,**kwargs):
#         print("Start..")
#         res = func(*args,**kwargs)
#         print("End..")
#         return res
#     return wrapper

# def debug(func):
#     @functools.wraps(func)
#     def wrapper(*args,**kwargs):
#         args_repr = [repr(a) for a in args]
#         kwargs_repr = [f"{k}={v!r}" for k,v in kwargs.items()]
#         signature = ", ".join(args_repr + kwargs_repr)
#         print(f"calling {func.__name__}({signature})")
#         result  = func(*args,**kwargs)
#         print(f"{func.__name__!r} returned {result!r}")
#         return result
#     return wrapper

# @debug
# @start_end_decorator
# def say_hello(name):
#     greeting = f"hello {name}!"
#     print(greeting)
#     return greeting 


# say_hello("ashish")

"CLASS DECORATOR"

"class decorator is same as function decorator"

# class countCalls:
#     def __init__(self,func):
#         self.func = func 
#         self.num_calls = 0
    
#     def __call__(self,*args,**kwargs):
#         self.num_calls +=1
#         print(f"It is executed {self.num_calls} times")
#         return self.func(*args,**kwargs)

# @countCalls
# def say_hello():
#     print("hello ashish!")

# say_hello()
# say_hello()

"GENERATOR IN PYTHON"

"GENERATOR: Generator are the function  that returns an objects that itertator over it's generates the items insides the objecte easily only one at a time "
'Generator are very memory efficient'
"create a generator"

# def mygenerator():
#     yield 1
#     yield 5
#     yield 3
    
# mygn = mygenerator()

# # for i in mygn:
# #     print(i)

# # print(next(mygn))
# # print(next(mygn))
# # print(next(mygn))

# # print(sum(mygn))

# print(sorted(mygn))


# def countDown(num):
#     print("Starting...")
#     while  num>0:
#         yield num
#         num -=1

# cd = countDown(4)
# print(next(cd))

# print(next(cd))
# print(next(cd))
# print(next(cd)) # it over the limits of iterator then given an error StopIteration

"Generator save the more memory this is it's advantages"
# import sys

# def firstn(n):
#     nums = []
#     num = 0
#     while num<n:
#         nums.append(num)
#         num += 1
#     return nums 


# def firstn_gen(n):
#     num = 0
#     while num<n:
#         yield num 
#         num +=1

# print(sum(firstn(1000000)))
# print(sum(firstn_gen(1000000)))

# print(sys.getsizeof(firstn(1000000)))
# print(sys.getsizeof(firstn_gen(1000000)))

"fibbonaci examaple"

# def fibbonaci_dec(limit):
#     a,b = 0,1
#     while a<limit:
#         yield a 
#         a,b =b,a+b
         
# fib = fibbonaci_dec(20)
# for i in fib:
#     print(i)

"Generator Expression are the same way like list comprehension but with parenthesis ()"
import sys

"generator expression "
mygenerator = (i for i in range(20) if i%2==0 )

# for i in mygenerator:
#     print(i)
    
print(sys.getsizeof(mygenerator))
    
"comprehension list"

mylist =[i for i in range(20) if i%2==0 ]
print(sys.getsizeof(mylist))