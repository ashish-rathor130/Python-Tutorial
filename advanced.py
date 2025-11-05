'LIST : ordered ,mutable, allows duplicates elements'

# mylist = ["Animals","Birds","Dog","Cat"]
# print(mylist)

'empty list'

# empty_list = list()
# print(type(empty_list))

'add element in list by append '
'all function in list'

# print(mylist)
# mylist.append("Pigeon")  # append() add the elment at last
# print(mylist)
# mylist.pop()            # pop() remove the element at last only
# print(mylist)
# mylist.remove("Animals") # remove() function can remove the give elements
# print(mylist)
# a = mylist.count('Birds')  # count() function count the elements
# print(a)
# print(len(mylist))         # len() return the length of list
# mylist.reverse()           # it can reverse the list elements
# print(mylist)
# mylist.clear()             # clear() function can clear the list
# print(mylist)
# mylist.extend("shiva")     # all letter converted into seprate elements
# print(mylist)
# print(mylist.index("s"))   # it return the index of the elements
# mylist.insert(2,"Ashish")  # it insert the element at given index
# print(mylist)
# mylist.sort()              # it sorted the list according to length
# print(mylist) 

"first type sort"
# list1 = [-1,0,-5,3,1,2]  # it can sorted in accending order
# print(list1)
# list1.sort()
# print(list1)

'second type  sort'
# mylist = [-1,2,-3,4,5]
# print(mylist)
# newlist = sorted(mylist)
# print(newlist)

'if entering the same elem in list multiple time'

# list1 = ["words"]*6
# print(list1)

'we can also add the list'

# list1 = list("Ashish")
# list2 = list("Rathor")
# newlist = list1 +list2
# print(newlist)

"slicing of list"

# mylist = ["doog","cat","Elephant","Horse"]
# print(mylist[:2])   # it print elem from begin to index 2
# print(mylist[1:3])  # it print elem from index 1 elem to < index 3 elem
# print(mylist[1:])   # it print elem from index 1 to end 

'''NOTE: in list slicing starting index elem is involve
        and last index is elem not involve'''

# list1 = [1,2,3,4,5,6,7]
# print(list1[::3])    # it print elem with remainder 3
# print(list1[-5::-1]) # it print elem from reverse index -5 to end 
# print(list1[::-2])   # it print elem from reverse with 2 differe

"copy vs orignal"
# list_org = [1,2,3,4]
# list_cpy = list_org           # this is not a cpy of list we assign a vlue only 

# list_cpy = list_org.copy()  # use copy() function to copy list 
# list_cpy = list(list_org)   # use other option to copy 
# list_cpy = list_org[:]      # use other option to copy 
# list_org.append("A.R.")
# print(list_org)
# print(list_cpy)

"use this to squre all list elem"

# mylist = [1,2,3,4,5]
# newlist = [i * i for i in mylist]  # it return the sqr all elem list "list comprehension"
# print(mylist)
# print(newlist)  

'''2 TUPLE: tuple is a collection data type that is ordered, immutable,allows 
         duplicates elements main different tuple elem can not be changed'''

'tuple or not'         
# mytuple = ("Ashish",345,45)     # tuple
# mytuple1 = "dig","sleep","bell" # tupel
# mytuple2 = ("ashish")           # not tuple it's a string
# mytuple3 = ("ashish",)           # it is a tuple
# print(mytuple,mytuple1,mytuple2,mytuple3)

# mytuple = tuple(["apple","banana",30,"papaya",25])
# print(mytuple)
# print(type(mytuple))  # use type() function to check type

"Slicing of tuples"

# print(mytuple[:5])
# print(mytuple[1:4])
# print(mytuple[1:])
# print(mytuple[:])   
# print(mytuple[::-1])   
# print(mytuple[::2])   

'traverse the element of tuple'
# for i in mytuple:
#     print(i)
    
# if "apple" in  mytuple:
#     print("Yes")
# else:
#     print("no")

"conver to list to tuple "

# mytup = ("dog","cat","paython",23,49)
# my_list = list(mytup)      # it's a list
# print(my_list)

# mytuple = tuple(my_list)   # it's a tuple
# print(mytuple)

import sys  # to get the size of list and tuple

# my_list = [0,1,2,"Hello",True]
# my_tuple =(0,1,2,"Hello",True)

# print(sys.getsizeof(my_list),"bytes")
# print(sys.getsizeof(my_tuple),"bytes")

# import timeit

# print(timeit.timeit(stmt="[0,1,2,3,4,5]",number = 1000000))
# print(timeit.timeit(stmt="(0,1,2,3,4,5)",number = 1000000))

'NOTE :Tuple can be more efficient then list'

'DICTIONARY IS THE KEY VALUEPAIRES , UNORDERED, MUTABLE'

# mydic1 = {
#         "animals":["dog","cat","horse"],
#         "birds": ["sparrow","peacock","pigeon"]
# }
# print(mydic1)

# mydic2 = {"name":"max","age":24,"city":"New York"}
# print(mydic2)

# mydic3 = dict(name = "ashish",age = 20,city = "hapur")
# print(mydic3)

# mydic = {"name": "ar","age":20,"city":'hapur'}
# print(mydic)
# value = mydic['name']       # we can mute the value from it's key
# print(value)

# mydic["email"] = 'ashi@xyz' # we can add the keyvalue pair in the dictionary
# print(mydic)

# mydic.update({"study":"sanskar","course":"BTech"})  # we can update the dict
# print(mydic)

# del mydic["email"]    # we can delete the keyvalues pair form dict
# print(mydic)

# mydic.pop("course")   # we can delete the key 
# print(mydic)

# mydic.popitem()       # it remove the keys form last
# print(mydic)


# if 'name' in mydic:
#         print(mydic["name"])
# else:
#         print("No")

# try:
#         print(mydic["city"])
# except:
#         print("Error")
        
# print(mydic.values())
# print(mydic.keys())

# for i in mydic.keys():   # to print all keys of dict
#         print(i)
        
# for i in mydic.values():  # to print all values of dict
#         print(i)
        
# for key,value in mydic.items():  # to print all key values pairs
#         print(key,value)
        
' original vs copy dict'

# mydic = {"name":"Ashish","age":20}
# mydic1 = {"name":"Shivani","age":18,"city":"hapur"}
# # dic_copy  = mydic.copy() # copy() function use to copy
# dic_copy  = dict(mydic)    # other copy method
# dic_copy.update(mydic1)
# print(mydic)
# print(dic_copy)

# tuples = (1,2)
# mydic = {tuples:34}
# print(mydic)

"SET : unordered , mutable, no duplicates"

# myset = {1,2,3,4,5}
# print(myset)

'empty set'
# myset1 = set()
# print(type(myset1))

"we can add the element in set"
# myset1.add(1)
# myset1.add(2)
# myset1.add(3)
# print(myset1)

'we can remove and discard the element'
# myset1.remove(3)
# myset1.discard(2)
# print(myset1)

'to empty the set'
# myset1.clear()
# print(myset1)

'use pop to remove the arbitrary elem'
# myset1.pop()
# print(myset1)

'we can atribute the all element of set'

# for i in myset1: 
#         print(i)

# myset = {1,2,3,4,5}

# if 1 in myset:
#         print('yes')
# else:
#         print("no")
        
# odds = {1,2,3,4,5,7}
# even = {0,2,4,6,8}        
# primes = {1,3,5,7}        

' to find the union'
# u = odds.union(even)
# print(u)
# u1 = odds.union(even).union(primes)
# print(u1)
# u3 = odds.union(even,primes)
# print(u3)

' to find intersection'
# inter = odds.intersection(even)
# inter1 = odds.intersection(even,primes)
# print(inter)
# print(inter1)

' to find set difference'
# setA = {1,2,3,4,5,6,7,8,9}
# setB = {1,2,3,10,11,12}

'A-B'
# diff = setA.difference(setB)
# print(diff)

'B-A'
# diff1 = setB.difference(setA)
# print(diff1)

'symmetric diff'
# diff2 = setA.symmetric_difference(setB)
# print(diff2)

# diff1 = setA.update(setB)
# diff2 = setA.intersection_update(setB)
# diff3 = setA.difference_update(setB)
# diff4 = setA.symmetric_difference_update(setB)

# print(diff3)

"set function "

# a = {1,2,3,4,5,6}
# b = {1,2,3}
# f = {7,9,8}

# c = a.issubset(b)     # if a's all element present in b 
# d=  a.isdisjoint(f)   # if both set contains diff elements 
# e = a.issuperset(b)   # b all element is in the set a

# print(c)
# print(d)
# print(e)

"copy the set"

# set1 = {1,2,3,4,5,6}
# set2 = set1
# set2.add(9)

# print(set2)
# print(set1)  # this is not a copy it will change the original one

'use copy() function '

# set2 = set1.copy()
# set2.add(9)
# print(set2)  
# print(set1)

"use set to copy"

# a = {1,2,3,4,5}
# b = set(a)
# b.add(10)
# print(b)
# print(a)

''' frozenset([list]) is a function don't allow add or delete element'''

# froz = frozenset([1,2,3,4,5])

# froz.add(45) # not allowed
# froz.remove(45) # not allowed
# print(froz)

"frozen set allow copy , intersection, union , issubset, issuperset, isdisjoint"

# fs1 = frozenset([1,2,3,4,5])
# fs2 = frozenset([1,2,3,5,6,7,8])

# fs3 = fs1.intersection(fs2)
# fs4 = fs1.union(fs2)
# fs5 = fs1.issubset(fs2)
# fs6 = fs1.issuperset(fs2)

# print(fs3)
# print(fs4)
# print(fs5)
# print(fs6)

"    STRING    "

'STRING: ordered, immutable , textrepresentation '

# name = "I\'m programmer"
# name1 = "I'm programmer"
# print(name)
# print(name1)

' for multiple line string use """write your text"""  '

# mul_str = """This is a  
# multiline string"""
# print(mul_str) 

# my_str = '''This is a \
# multiline string'''  # use \ for avoiding next line
# print(my_str)

# my_str = "Hello world"

# my_str[0] = 'A'  # string is immutable so it will not be change
 
# char = my_str[0]     # it print the first char of string
# char1 = my_str[0:5]  # it print the all char in this indexes range
# char2 = my_str[-1]   # it will print the character from the last
# char3 = my_str[:]    # it will total char strating to end
# char4 = my_str[::2]  # it will print with skipping the 1 char from last
# char5 = my_str[::-1] # it will reverse the string 

# print(my_str)
# print(char)
# print(char1)
# print(char2)  
# print(char3)  
# print(char4)  
# print(char5)  

'concatenate the string by + operator means add the string'

# greeting = "Good morning"
# name = "Rohan"

# concat = greeting + " " + name
# print(concat)

'iterate the string by for loop'

# for i in greeting:  
#         print(i) 

'to check char is present in greeting or not ='

# if 'r' in greeting:
#         print('yes')
# else:
#         print('no')
 
' to remove the white space in str by strip() function'

# name = "    AR WORLD    "
# print(name)
# name = name.strip()  # it remove the white space 
# print(name)

'all string function '

# myname = "Ashish Rathor"

# name1 = myname.upper()
# name2 = myname.lower()
# name3 = myname.capitalize()
# name4 = myname.replace("Rathor",'rathor')
# name5 = myname.endswith('r')
# name6 = myname.find('a')
# name7  = myname.index('r')
# name8   = myname.startswith('a')



# print(name1)
# print(name2)
# print(name3)
# print(name4)
# print(name5)
# print(name6)
# print(name7)
# print(name8)

'list and string'

# my_str = "How you are working"
# print(type(my_str))
# print(my_str)


# my_list = list(my_str)  # created it's each char is an elem of list
# print(type(my_list))
# print(my_list)

'using split() function to convert strint to list'
# my_list1 = my_str.split()  # it's convert each word into elem of list
# print(my_list1)

'or use argument in split() function'

# my_str = "how,you,are,learning"
# my_list = my_str.split(",")
# print(my_list)

'convert list into string'
# new_str = " ".join(my_list)
# print(new_str)


'Bad method to conver list into string'

# from timeit import default_timer as timer  # to check time complexcity
# start  = timer()
# mylist = ["A"]*1000000
# mystr = ""
# for i in mylist:
#         mystr += i
# Stop = timer()
# print(Stop-start)

' Good method to convert list into string by ''.join(string) '
# start = timer()
# newstr = ''.join(mylist)
# Stop = timer()
# print(Stop-start)

" STRING FORMATING METHOD "

'that is % , .format() , f-Strings'
' % method '
# my_string = "Hello world"
# my_string = "This is String %s" %my_string
# print(my_string)

# my_int = 45
# my_int = "This is a number: %d" %my_int
# print(my_int)
 
'Example'
# table = int(input("Enter the number:"))
# for i in range(1,11):
#         print("%d x %d = %d" %(table ,i , table*i))

 
# my_float = 3.12345454
# # my_float = "This is a float = %f" %my_float #it's give 6 digit of decimal default
# my_float1 = "This is a float = %.2f" %my_float  # like this we custom the decimal digit
# print(my_float)
# print(my_float1)

" .format() method"
# num1 = 134
# num2 = 45.45454
# # num1 = "This is a number = {}".format(num1)
# # num2 = "This is a float : {}".format(num2)
# num3 = "This is a float : {:.2f}".format(num2)  # custom decimal digit
# num4 = "This is int {} and float {}".format(num1, num2)

# print(num1)
# print(num2)
# print(num3)
# print(num4)

'f-String most usefull and concise'

# num1 = 45
# num2 = 59
# # num3 = f"This is num1 = {num1} and num2 = {num2}"
# num3 = f"This is num1 = {num1*2} and num2 = {num2}"
# print(num3)

"COLLECTIONS"
'It contains Counter ,namedtuple , OrderDict , DefaultDec, Deque'

# from collections import Counter  

'Counter is a container which store the keys and count the values'

# my_string = "aaaabbbcc"
# my_counter = Counter(my_string)

# print(my_counter)
# print(my_counter.items())
# print(my_counter.keys())
# print(my_counter.values())
# print(my_counter.most_common(2))  #'2 gretest elem'
# print(my_counter.most_common(1)[0]) # to excess the tupple
# print(my_counter.most_common(1)[0][0]) # to excess the tupple 1st elem
# mylist = my_counter.elements()
# print(list(mylist))

'Named Tuple is used to make light weight object like struct'

# from collections import namedtuple

# Point = namedtuple('Point', 'x, y')
# pt = Point(2,5)  
# print(pt)
# print(pt.x , pt.y)  # we can exccess the value of point

' OrderedDict :it is a regular diction it order the items'

# from collections import OrderedDict
# # ordered_dict = {}
# ordered_dict = OrderedDict()
# ordered_dict['c'] = 2
# ordered_dict['b'] = 3
# ordered_dict['d'] = 4
# ordered_dict['a'] = 1

# print(ordered_dict)

'DefaultDict'
'it is also similar to user dictionary container different is it has default value '

# from collections import defaultdict

# d  = defaultdict(int) # we can use also float list tupple and more
# d['a'] = 1
# d['b'] = 2
# print(d['a'])
# print(d['b'])
# print(d['c'])   # it print the default int value don't give an key erro like simple list

'deque is used to add or remove elements'

# from collections import deque

# d = deque()
# d.append(1)
# d.append(2)      # add the element
# d.append(3)

# print(d)
# d.appendleft(5)  # add the elem at left side
# print(d)
# d.popleft(5)     # remove the elem at left side
# print(d)        
# d.pop()         # remove the elem at last
# print(d)
# d.clear()       # it clear the all elem
# print(d)
# d.extend([5,6,7]) # add the list to deque
# print(d)

# d.extendleft([5,6,7]) # add the list to left side of deque
# print(d)
# # d.rotate(2)
# d.rotate(-7)
# print(d)


'ITERTOOLS'
'itertoold: product, permutations ,combinations ,acumulate , groupby , and infine iterators'

'product'
# from itertools import product
# a = [1,3]
# b = [2,3]
# prod = product(a,b, repeat = 2)
# print(list(prod))

'permutations'

# from itertools import permutations
'it give the different odering'
# a = [1,2,3]
# perm = permutations(a)
# print(list(perm))

# text = "ashi"
# perm = permutations(text,2) # we pass the len of each set
# total = list(perm)   
# print(total)

'combinations'

# from itertools import combinations , combinations_with_replacement

# c = [1,2,3,4]
# comb = combinations(c,2)
# print(list(comb))

# comb_with = combinations_with_replacement(c,3)
# print(list(comb_with))

'accumulate'
' it return a sum as other binary values'
'accumulate works as fibbonaci series'

# from itertools import accumulate
# import operator
'exam1'
# a = [1,2,3,4]
# accu = accumulate(a)
# print(a)
# print(list(accu))

'exam2'
# a = [1,2,3,4]
# accu = accumulate(a, func= operator.mul)
# print(a)
# print(list(accu))  # multiply the fibbonaci series like

'exam3'
# a = [1,2,5,3,4]
# accu = accumulate(a, func = max)
# print(a)
# print(list(list(accu)))


'groupby'
' that iterator return the keys and group of iterator'

# from itertools import groupby


# def smaller_than3(x):
#         return x<3
# a = [1,2,3,4]
# # gb = groupby(a, key = smaller_than3)
# gb = groupby(a, key = lambda x: x<3)
# for key, values in gb:
#         print(key, list(values))

'other example'
# a = [{'name':'ashish','age':20,},{'name':'ashish','age':20,}
#      ,{'name':'ashish','age':23,},{'name':'ashish','age':20,}]

# gb = groupby(a, key = lambda x:x['age'])
# for key, values in gb:
#         print(key, list(values))
        
'INFINITE ITERATOR'

from itertools import count, cycle , repeat

'it iterate the infinite loop until we make the stop condition'
'COUNT'
# for i in count(10):
#         print(i)
#         if i == 100:
#                 break

'CYCLE'
'it iterate the given data and crete infinite cycle until we make the stop condition'

# list = [1,2,3,4]
# for i in cycle(list):
#         print(i)
#         if i== 4:
#                 break

'REPEAT'
'It repeat the given data infinitely '

# for i in repeat(3):
#         print(i)
        
'lambda is a one line anemulus function'
'lamda argument :expression'

'lambda function'
# add20 = lambda x: x+20
# print("Addition:",add20(10))

# mul = lambda x,y: x*y
# print("multiplication:",mul(4,5))


'simple function'
# def add20(x):
#         return x+20
# print(add20(10))

'USE OF LAMBDA FUNCTION'


# points2D= [(2,4),(4,5),(-4,6),(8,3)]

'it sorted according the first value'
# points2D_sorted = sorted(points2D)

'it sorted according the second value'
# points2D_sorted = sorted(points2D, key=lambda x: x[1])

'it sorted according to the sums of two values'
# points2D_sorted = sorted(points2D, key=lambda x: x[0] + x[1])

# print(points2D)
# print(points2D_sorted)

'MAP FUNCTION TRANSFROM A FUNCTION WITH EACH ELEMENT'
'map(func, sequence)'
'filter(func, sequence)'
'reduce(func, sequence)'

'map function'
# lista = [1,2,3,4]
# b = map(lambda x: x*2,lista)
# print(list(b))

'other way'
# c = [2*i for i in lista]
# print(c)

' filter function '
# even = filter(lambda x: x%2==0, lista)
# print(list(even))

'other way'
# even_list = [i for i in lista if i%2==0]
# print(even_list)

'reduce function'
'reduce function return a single value by taking to argument'

# from functools import reduce
# a = [1,2,3,4] 
# red_fun = reduce(lambda x,y: x*y, a)
# print(red_fun)

'EXCEPTIONS'
'it contains some errors like syntax error sementic error to maintain this use exception'

'raise exceptions'
# a = -5
# if a<0:
#         raise Exception("a should be positive")

'assertion error'
# a=-6
# assert(a>=0) , 'x is not  positive'

'handle error by try and except'
'first type'
# try:
#         a = 20/0
# except:
#         print("There is an error")

'second type'

# try:
#         a = 20/0
# except Exception as e:
#         print(e)

'third type'
# try:
#         a = 20/0
#         b= a+"h"
# except ZeroDivisionError as e:
#         print(e)
# except TypeError as e:
#         print(e)
# else:
#         print('everything is fine')
# finally:
#         print("cleaning up...")

'create your own exception'

# class ValueTooHighError(Exception):
#         pass

# def test_value(x):
#         if x>100:
#                 raise ValueTooHighError('value is too high')

# try:
#         test_value(200)
# except ValueTooHighError as e:
#         print(e)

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

'LOGGING'

import logging

'CHANGE THE CONFIGURATION OF LOGGING'
# logging.basicConfig(level= logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', datefmt='%m/%d/%y %H:%M:%S')

# logging.debug('This is a debug message')
# logging.info('This is an info message')
# logging.warning("This is a warning message")
# logging.error('This is an error message')
# logging.critical("This is a critical message")

'CREATE YOUR OWN LOGGER OR MODULE'

'''create the other file with name helper.py and import in this file like

import logging

logger = logging.getLogger(__name__)
logger.propagate = False  # if do not propegate in output window
logger.info("Hello from fillet file")
'''
"and import this file helper.py as module in old file like this"
# import helper 

'CREATING A FILE HANDLER'




