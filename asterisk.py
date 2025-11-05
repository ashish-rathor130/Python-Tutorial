" ASTRICK OPERATOR "

# * * * * * * * 

# multi = 5*5 
# print(multi)

# res = 2 ** 3    # ** use for power 2 to the power 3
# print(res)

" create list with same elements"

# zerols = [0]*10
# zerotup = [0,1]*10
# mystr = "ashish "*5

# print(zerols)
# print(zerotup)
# print(mystr)

"use * in args and kwargs"

# def foo(a,b,*args,**kwargs):
#     print(a,b)
#     for a in args:
#         print(a)
#     for key in kwargs:
#         print(key , kwargs[key])
        
# foo(1,2,3,4,five = 5, six = 6, seven  =7)

"other example to enforce the items"

# def foo(a,b,*,c,d):
#     print(a,b,c,d)

# foo(1,2,c = 4, d = 5)

"unpacking the container"
# def unpacking(a,b,c,d):
#     print(a,b,c,d)

# myls = [1,2,3,4]
# unpacking(*myls)

# mydic = {'a':1,"b":2,"c":3,"d":4}
# unpacking(**mydic)

"unpacking the elements in last"

# numbers = [1,2,3,4,5,6]
# *begining,last = numbers

# print(begining) #it pack the n-1 elements
# print(last)     #it pack the last element

# begining,*last = numbers
# print(begining) #it pack the last elements
# print(last)     #it pack the n-1 elements


"we can use * for unpack the items like this given below"
# numbers = (1,2,3,4,5,6)
# begining,*middle ,last = numbers     
# print(begining) #it pack the starting elements
# print(middle)   #it pack the middle elements
# print(last)     #it pack the ending elements

"list tuple and set merging into list"

# myls = [1,2,3,4,5]
# mytup = (6,7,8,9)
# myset = {10,11,12}

# newls = [*myls,*mytup, *myset]
# print(newls)

'merged the dictionary'

dict_1 = {'a':1,"b":2,"c":3}
dict_2 = {'e':1,"f":2,"g":3}

merged_dict = {**dict_1, **dict_2}
print(merged_dict)