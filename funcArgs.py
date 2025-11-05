'''
- The difference between arguments and parameters
- Positional and keyword arguments
- Default arguments
- Variable-length arguments (*args and **kwargs)
- Container unpacking into function arguments 
- Local vs. global arguments
- Parameters passing (by value or by refference?)

'''

"parameters: parameter is that variable which is give to the function to pass the value"
"arguments : An arguments is that value which is given to the function parameters during function call"

# def print_name(name):
#     print(name)
    
# print_name("ashish")  # here "ashish" is the arguments of print_name() function

"Positional and Keyword arguments"

# def posi_kw(a,b,c):
#     print(a,b,c)
    
# posi_kw(1,2,3)   # print the value which the printing sequence
# posi_kw(c =2,b = 1, a = 3) # when we use key word the order is not required
# posi_kw(1,b= 2, c = 3)   # we can mix the arguments first value get the first parameter 

"default value to the function"

# def default_value(name = "ashish",age = 19):
#     print(f"{name} is {age} year old")

# default_value()  # if we don't give the value to function it get default value of the function

"VARIABE LENGTH ARGUMENTS"

# def len_args(*args): 
#     print(args)

# len_args(1,2,3,4,5,6)  # it takes any no of positional arguments which is return is tuple

# def len_kwargs(**kwargs): 
#     print(kwargs)

# len_kwargs(fname = "ashish",m_name = "rathor",l_name = False) # it takes the any numbers of keywords args and return in dictionary

"using positional, args , kwargs together"

# def foo(a,b,*args,**kwargs):
#     print(a,b)
#     for arg in args:
#         print(arg)
#     for key in kwargs:
#         print(f"{key} {kwargs[key]}")
        
# foo(1,2,3,4,5,six = 6, seven = 7,eight = 8) 

"FORCE KEYWORD ARGUMENTS:we can enfoce with specify the arguments"

# def foo(a,b,*,c,d): # every paramenter after the * is the keyword parameters
#     print(a,b,c,d)

# # print(1,2,3,4)      # it give an error due to keywords arguments
# print(1,2,c=3,d=4)  # it have to pass the value with keywords

'other force example '

# def force_args(*args,last):
#     for arg in args:
#         print(arg)
#     print(last)

# # force_args(1,2,3,4) # it raise an error
# force_args(1,2,3,last = 4)
    
"UNPACKTING FUNCTION ARGUMENTS"

def unpac_func(a,b,c):
    print(a,b,c)

# mylist = [1,2,3]
# unpac_func(*mylist)  # the length of the items is same with the function parameters

# mytuple = (1,2,3)
# unpac_func(*mytuple)

# mydic = {"a":1,"b":2,"c":3}  
# unpac_func(**mydic)        # it has the same keys which are in functions 


"GLOBAL VS LOCAL VARIABLE "

# def foo():
#     x = number
#     number = 3
#     print("number inside the function :",x)
    
# number = 0
# foo()
# print(number) # that raise an local variable error how to solve this

"solution"

# def foo():
#     global number
#     x = number
#     number = 3
#     print("number inside the function:",x)    

# number = 0
# foo()
# print(number)
'other'
# def foo():
#     number = 3 

# number = 0
# foo()       # this function wan't modify the number value due local variable for solu use global keywords
# print(number)  

"Passing value by call by value or refference"

'''there is a difference btw mutable or immutable datatype
    mutable elements can be change
    immutable can't be change
    mutable contains immutable elements can be change
'''

# def foo(x):
#     x = 4
# var = 10
# foo(var)    # does't modify due to immutable iteger datatype or local global phenomena
# print(var)

"call by function"

# def foolist(myls):
#     myls.append(4)
#     myls[0] = -1

# mylist = [1,2,3]
# foolist(mylist)  # if modify due to mutable in fucntion calling 
# print(mylist)

'other example rebinding'

def rebind(myls):
    # myls = [10,20,30,40] #this will not affect the list
    # myls += [10,20,30] # it change the list given to the function
    myls = mylist+[10,20,30]  # it does't change
    myls.append(56)
    myls[0] =29
    
mylist = [1,2,3,4]
rebind(mylist)
print(mylist)