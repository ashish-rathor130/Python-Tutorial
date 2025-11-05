'''Python have a different different module to generate a random numbers '''
'''strong cryptography random number is numpy random module'''

import random

'''it is used to generate sudo random number for various distribution it is reproduceable no'''

# a = random.random() #generate the float random btw 0 to 1 
# print(a)

# b = random.uniform(1,10)  # give a specific range which produce floating number in given range
# print(b)

# c = random.randint(1,10) # give the random integer btw the given range (it include upper range)
# print(c)

# d = random.randrange(1,10) # give the random integer btw the given range (it don't include upper range)
# print(d)

# e = random.normalvariate(0,1)  # it is used for normal distribution (statics)
# print(e)


# mylist = list("ASHISH")

# a  = random.choice(mylist)  # give the random char from the list
# print(a)
# # to pic unique char in specific no

# b = random.sample(mylist,3)
# print(b)

# # pic the elements multiple times 
# c = random.choices(mylist,k = 3)
# print(c)

# # to suffle the random list
# random.shuffle(mylist)
# print(mylist)

"SEED FUNCTION : it's reproduceable so not for security purpose "

# random.seed(1)
# print(random.random())
# print(random.randint(1,10))

# random.seed(2)
# print(random.random())
# print(random.randint(1,10))

# random.seed(1)
# print(random.random())
# print(random.randint(1,10))

# random.seed(2)
# print(random.random())
# print(random.randint(1,10))

"SECRET FUNCTION : It's used for security purpose and account authentication"

# import secrets

# a = secrets.randbelow(10) # it produce the ture integer btw 0 to upper range 10 which is not included
# print(a)
# b = secrets.randbits(4) # it returns bits random value binary num (1111)
# print(b)

# mylist = list("ASHISH")
# c= secrets.choice(mylist)  # that is not produceable
# print(c )

import numpy as np

# a = np.random.rand(2,3)  # it take dimension to print the nd array
# print(a.ndim)

# b = np.random.randint(0,10,3) # give the value in the given range upper range excluded 
# d = np.random.randint(1,10,(4,5)) 
# print(d)

# arr = np.array([[1,2,3],[4,6,4],[2,3,4]])
# print("Given Array\n")
# print(arr)
# print("Suffle Array\n")
# np.random.shuffle(arr)
# print(arr)

" seed method in numpy"

# np.random.seed(1)
# print(np.random.rand(3,3))
# np.random.seed(1)
# print(np.random.rand(3,3))
