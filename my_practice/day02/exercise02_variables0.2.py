import exercise01_variables as data

print(type(data.first_name))
print(type(data.last_name))
print(type(data.full_name))
print(type(data.country))
print(type(data.city))
print(type(data.age))
print(type(data.year))
print(type(data.is_married))
print(type(data.is_true))
print(type(data.is_light_on))
print(type(data.say_hi))
print(type(data.is_false))
print(type(data.middle_name))

#2
print(len(data.first_name))

#3
if len(data.first_name) > len(data.last_name):
    print(f"{data.first_name} is longer than {data.last_name}")

if len(data.first_name) < len(data.last_name):
    print(f"{data.first_name} is shorter than {data.last_name}")
else:
    print(f"{data.first_name} is equal to {data.last_name}") 

#4
num_one = 5
num_two = 4

#5
total =- num_one + num_two

#6
diff = num_one-num_two

#7
product = num_one*num_two

#8
division = num_one/num_two

#9
remainder = num_one%num_two

#10
exp = num_one**num_two

#11
floor_division = num_one//num_two

#12.1
from math import pi
r = 30

area_of_circle = pi * r**2
print("12.1: ",area_of_circle)

#12.2
circum_of_circle = 2 * pi * r
print("12.2: ", circum_of_circle)

#12.3
radius = int(input("enter radius:"))

area = pi * radius**2
print(f"the area is: {area}")

#13
first = input("first name: ")
last = input("last name: ")
count = input("country: ")
age_me = int(input("age: "))

print(first,last,count,age_me)
