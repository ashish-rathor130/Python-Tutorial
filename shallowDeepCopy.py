'Shallow VS Deep Copying'

"- shallow copy : one level deep, only references of the nested child objects"
"- deep copy: full independent copy "
import copy

org = 5
cpy = org  # it not acutal a copy is it is assigning with the refference
cpy =  20
print(cpy)
print(org)

"compare with this"
org = [1,2,3,4,5]
# cpy = org  # it not acutal a copy is it is assigning with the refference
'use these methods for deep copy' 
# cpy = copy.copy(org)
# cpy = org.copy()
"shallow copy"
# cpy = list(org)
# cpy = org[:]

# cpy[0]= -10   # it changes the both elements
# print(cpy)
# print(org)

"one level copy (shallow)"

# org = [[1,2,3,4],[5,6,7,8]]
# cpy = copy.copy(org)
# cpy[0][1] = -20

# print("original:",org)  # that will changes the both org and copy it working with one level only 
# print("copy:",cpy)

"use copydeep() function for list tuple"

# org = [[1,2,3,4],[5,6,7,8]]
# cpy = copy.deepcopy(org)
# cpy[0][1] = -20

# print("original:",org)  
# print("copy:",cpy)


"other most important example"
'shallow copy'
# class Student():
#     def __init__(self,name,age):
#         self.name = name,
#         self.age = age
    
# s1 = Student("ashish",20)
# s2 = copy.copy(s1)
# s2.age = 25
# print(s2.age)
# print(s1.age) 

'use deep copy'

class Student:
    def __init__(self,name,age):
        self.name = name,
        self.age = age
    
s1 = Student("ashish",20)
s2 = Student("nitin",21)

class Company:
    def __init__(self,boss,employee):
        self.boss = boss
        self.employee = employee 
        
company = Company(s1,s2)
clone_company = copy.deepcopy(company)
clone_company.boss.age = 50 

print("clone_company age:",clone_company.boss.age)
print("company age:",company.boss.age)
