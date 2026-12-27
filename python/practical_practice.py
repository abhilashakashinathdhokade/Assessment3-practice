#py basics


#1.data types

a = 10                 # int
b = 10.5               # float
c = "Python"           # string
d = True               # boolean
e = [10, 20, 30]       # list
f = (10, 20, 30)       # tuple
g = {"name": "A", "age": 22}  # dictionary


print(type(a))

#2. Operators

a = 10
b = 3

print(a + b)   # Addition
print(a - b)   # Subtraction
print(a * b)   # Multiplication
print(a / b)   # Division
print(a // b)  # Floor division
print(a % b)   # Remainder
print(a ** b)  # Power


#3. Strings

name="python"

print(name.upper())
print(name.lower())
print(len(name))
print(name[0])   #access 1st letter of string
print(name[::-1])  #reverse string


#4. List, tuple and dictionary

#List – ordered and changeable.(mutable)

numbers=[10,20,30]

numbers.append(40)
numbers.remove(20)
print(numbers)


#Tuple – ordered and cannot be changed after creation.
numbers=(10,20,30)
print(numbers[0])
print(len(numbers))

#Dictionary – stores key-value pairs.

student={"name": "Abhi","marks":85}

print(student["name"])

student["marks"]=90
print(student)

# # Lesson 2: Conditions and loops

# # 1. If, elif and else

# # Q 1 Write a program to check whether a number is positive, negative or zero.

# n=int(input('enter a number'))

# if n > 0:
#     print("positive")
# elif n<0:
#     print("negative")
# else:
#     print("zero")        


# # 2. Even or odd  

# a=int(input("enter a number"))

# if a%2==0:
#     print("even")
# else:
#     print("odd")    



# 3. For loop
# Used to repeat a block of code.
#    ending value in range() is excluded.

for i in range(1,6):
    print(i)

# 4. While loop

i=1

while i<=5:
    print(i)
    i=i+1

# 5. Break, continue and pass
# - break: stops the loop.
# - continue: skips the current iteration.
# - pass: does nothing; acts as a placeholder.

# List comprehension

square=[]
for i in range(1,6):
    square.append(i*i)
print(square)   


squares=[i*i for i in range(1,6)]
print(squares)


even=[i for i in range(1,11)if i%2==0]
print(even)


#functions

# Practice Case Study: Library Management System (20 marks)

class Book:
    def __init__(self,bid,bname,auther,price):
        self.bid=bid
        self.bname=bname
        self.auther=auther
        self.price=price

    def display(self):
        print("book id:",self.bid)
        print("book name:",self.bname)
        print("book auther:",self.auther)
        print("book price:",self.price)

def calculate_fine(days):
       
        if days>10:
            fine=days*20
        else:
            fine=days*10 
        return fine       


b1=Book(101,"python","abhi",500)
b1.display()
try:
    price=-500
    if price<=0:
        raise ValueError("cant be negative or zero")
    b2=Book(102,"java","sharma",-500)
    b2.display()
except ValueError as e:
    print(e)

days=15
fine=calculate_fine(days)
print("total fine",fine)


