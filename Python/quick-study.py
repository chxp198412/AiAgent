"""
Quick study path
1.variable type
2.basic operation
3.data type
4.if...else
5.loop
6.function
7.file
8.exception
9.object
10.case study
"""


"""
1.Variable type
In python, variable doesn't need declaration
common data types are: int, float, string and boolean
"""

import json


# int
age = 25
print(age * 2)

#float
price = 9.99
print(price / 3)

#str, need use "" or ''
name = 'andy'
#note age and age_int are different data type
age = '123'
age_int = 123

print(f"hello,{name}")

# boolean
is_rain = False
print(not is_rain)

# type convert
# note, only same type variable can be operation or contact
num_str = "123"
num_int = int(num_str)
print(num_int)
print(num_int + 7)
print(num_str + "7")

#--------------------------------------------------------

# Basic Operation
"""
1.Arithmetic Operator
2.Comparison Operator
3.Logic Operator
"""
a = 10
b = 3
print("a + b:", a + b)
print("a - b:", a - b)
print("a * b:", a * b)
print("a / b:", a / b)
print("a // b:", a // b)
print("a % b:", a % b)
print("a ** b:", a ** b)

print("when a < 0")

a = -10
b = 3
print("a + b:", a + b)
print("a - b:", a - b)
print("a * b:", a * b)
print("a / b:", a / b)


"""
% in Python follows the rule: a == (a // b) * b + (a % b)

Since a // b = -4:

a % b = a - (a // b) * b
      = -10 - (-4 * 3)
      = -10 - (-12)
      = 2
"""
print("a // b:", a // b)

print("a % b:", a % b)
print("a ** b:", a ** b)

c = 3
print('a == b:', a==b)
print('a != b:', a != b)
print('a < b:', a < b)
print('a <= b:', a <= b)


"""
or rule (opposite of and):

If a is truthy, it returns a immediately (short-circuit).
If a is falsy, it returns c (the second operand)
"""
print("a or c:", a or c)

"""
General rule for and:\
If a is falsy (e.g. 0, '', None, False), it returns a immediately (short-circuit).
If a is truthy, it returns c (the second operand), regardless of c's value.
"""
print('a and c:', a and c)

#Data Types:list, dict, tuple, set
#list, tuple set can store different data type
#but set's element must can be hash, so can't store list and dict
#dict key must can be hash

"""
类型	英文	是否有序	是否可变	是否可重复
list	List	有序	可变（mutable）	可以
tuple	Tuple	有序	不可变（immutable）	可以
dict	Dictionary	有序（3.7+）	可变（mutable）	key 不可重复
set	Set	无序	可变（mutable）	不可重复
"""



#list:list is a data type, ordered, mutable, and can has duplicate
scores = [85, 90, 78]

#eidt
scores[1] = 95
print(scores)

#add
#append, add element in the list end
scores.append(38)
print(scores)

#insert, add element in index position
scores.insert(0, 100)
print(scores)

#delete
#pop without parameter, default delete last 1
scores.pop()
print(scores)

#pop with parameter, delete index position's elelemt
scores.pop(1)
print(scores)

#delete element by value, will delete first match one
scores.remove(95)
print(scores)

#delete by index
del scores[0]
print(scores)

#slice
letters = ['a', 'b', 'c', 'd', 'e']
print(letters[1:3]) #include 1, not include index 3, so it's [b,c]
print(letters[-1])

sequence = [x ** 2 for x in range(5)]
print(sequence)


#dict: no order, mutable, key-value data type
student = {
    'name' : 'andy',
    'age' : 25,
    'course' : ['python', 'math']
}


#safe visit, to avoid error
print(student['name']) #no error
#print(student['gender']) #get error without safeguard
print(student.get('gender', 'not found'))

#edit
student['name'] = 'test'
#add new key-value
student['gender'] = 'male'
#del key-value
del student['age']
#del student['age'] will through key error if key not existing

print(student)

#iterate
for k,v in student.items():
    print(f"{k}:{v}")

#get dict keys
print(student.keys())

#get dict values
print(student.values())

#get k,v
print(student.items())

#tuple：ordered, immutable
my_tuple = (1,2,3,'andy')

#transfer
#list to string
my_list = ['h', 'e', 'l', 'l', 'o']
my_str = ''.join(my_list)
print(my_str)

#list to tuple
my_list = ['1', '2', '3', 'a']
my_tuple = tuple(my_list)
print(my_tuple)


str_1 = "i love china"
my_list = str_1.split()
print(my_list)

#-------------------------------------------

#if elif else
age = 65
if age < 18:
    print("not adult")
elif age < 70:
    print("adult")
else:
    print("old")

#-------------------------------------------

#loop

#for loop
for i in range(5):
    print(i, end=",")

print()

#while count
count = 0
while count < 5:
    print(count, end = " ")
    count +=1

print()

"""
range() generates a sequence of integers, commonly used in for loops.

range(stop)               # from 0 to stop (exclusive)
range(start, stop)        # from start to stop (exclusive)
range(start, stop, step)  # with a step size

for i in range(5):
    print(i)
# 0 1 2 3 4

for i in range(2, 6):
    print(i)
# 2 3 4 5

for i in range(0, 10, 2):
    print(i)
# 0 2 4 6 8

for i in range(10, 0, -1):
    print(i)
# 10 9 8 7 6 5 4 3 2 1



stop is excluded (same left-inclusive, right-exclusive rule as slicing)
range() is lazy — it doesn't generate all numbers in memory at once. Convert it with list() to see all values

print(list(range(5)))  # [0, 1, 2, 3, 4]
"""

for i in range(5):
    print(i, end = ",")

print()

for i in range(2, 6):
    print(i, end = ",")

print()

for i in range(0, 11, 2):
    print(i, end = ",")

print()

for i in range(10, 0, -1):
    print(i, end = ",")

print()

#------------------------------------------------------------

#function
def greet(name, greeting = 'hello'):
    return f"{greeting}, {name}"
print(greet("Bob"))
print(greet("Alice", "caonima"))


#return multiple values
def calculate(a,b):
    return a+b, a * b

sum_result, product_result = calculate(1,2)
print(sum_result)
print(product_result)

print()

#-----------------------------------------------------------
#File Operation

with open("/Users/andychen/git/AiAgent/test.txt", "w") as f:
    f.write("hello world\n")
    f.write("goodbye\n")

with open("/Users/andychen/git/AiAgent/test.txt", "r") as f:
    lines = f.readlines()
    for line in lines:
        print(line)

data = {"name": "andy", "age": 25, "course": ["python", "math"]}

# dumps: Python对象 -> JSON字符串
json_str = json.dumps(data)
print(json_str)
# '{"name": "andy", "age": 25, "course": ["python", "math"]}'

# 格式化输出（缩进、中文不转义）
json_str = json.dumps(data, indent=4, ensure_ascii=False)

# loads: JSON字符串 -> Python对象
data2 = json.loads(json_str)
print(data2)


#------------------------------------------------------------
#try, except

try:
    result = 10/0
except ZeroDivisionError as e:
    print(f"error, {e}")

try:
    x = int(input("Please enter a number: "))
except ValueError:
    print("Please enter a number")
except Exception as err:
    print(f"Error: {err}")
else:
    print(f"Success! {x}")
finally:
    print("End")

#----------------------------------------------------------
"""
Class: A template/blueprint that defines the attributes (data) and 
methods (behavior) shared by a group of objects.

Object: An instance created from a class. Each object holds its own independent data.
"""

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, {self.name}!")

s1 = Student("John", 25)
s1.greet()
