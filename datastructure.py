#data type syntax in python 
name:str="Nafi"
age:int=18
print(name.upper())
height:float=25.0
married:bool=False
# array(list)in python(multiple data)
names:list=["nanda","nivu","nafi","hiba"]
# print all index in that array
print(names[0:3])
# Add a new data to list
names.append("vbn")
print(names[-1])
#tuple(data structure)
numbers:tuple=(1,2,3,4,5)
# numbers.__add__(6,7,8,9)

print(type(married))
num=(6,7,8,9)
#add 2 tuple
number=numbers+num
print(number)
# print(numbers[0:2])