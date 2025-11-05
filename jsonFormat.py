"JSON : (JAVA SCRIPT OBJECT NOTATION) It is a light weight data format used for data exchange it is heavily used in web application "

'How to decode and encode json data'
'''python       JSON
dict            object 
list,           tuple array
str             string
int,log,float   number
True            true
False           false
None            null 
'''
import json

person = {"name":"Jhone","age":30,"city":"newyork","hasChildere":False,"titles":["engineer","programmer"]}

"ENCODING OR SERIALIZATION"

"convert Python objects into JSON String "

# jsonFormat = json.dumps(person)

"use indent for indently arrange the objects"
# jsonFormat = json.dumps(person,indent=4,separators= (": ","= "))

"sort the sequences"
# jsonFormat = json.dumps(person,indent=4,sort_keys=True) #default sort_key is false
# print(jsonFormat)

"create a json file"

# with open('person.json','w') as file:
#     json.dump(person,file,indent = 4)

'''decoding and deserialization: a process to convert json string into python object'''

# jsonFormat = json.dumps(person)
# pythonObj = json.loads(jsonFormat)
# print(pythonObj) 

# with open('person.json','r') as file:
#     pythonObj = json.load(file)
#     print(pythonObj)
    
"Encode Custom object with class"

# class User():
#     def __init__(self,name,age):
#         self.name = name,
#         self.age = age 
    
# user = User('Ashish',19)

# def encode_user(o):
#     if isinstance(o,User):     # isinstance check the object is the instance of the class
#         return {'name':o.name,'age':o.age,o.__class__.__name__ : True}
#     else:
#         raise TypeError('User is not JSON serializable')   

# userJSON = json.dumps(user,default=encode_user)
# print(userJSON)

"other way to encode"
from json import JSONEncoder

class User():
    def __init__(self,name,age):
        self.name = name,
        self.age = age 
    
user = User('Ashish',19)

class UserEncoder(JSONEncoder):
    def default(self,o):
        if isinstance(o,User):
            return {"name":o.name,"age":o.age,o.__class__.__name__ :True}
        return JSONEncoder.default(self,0)

# userJSON = json.dumps(user,cls=UserEncoder)
# print(userJSON)    
    
userJSON = UserEncoder().encode(user)
print(userJSON)

def decode_user(dct):
    if User.__name__ in dct:
        return User(name = dct['name'],age = dct['age'])
    return dct 

pythonObj = json.loads(userJSON, object_hook=decode_user)
print(type(pythonObj))
print(pythonObj.name)