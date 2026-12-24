#Conditional Statement

a = int(input("enter a = "))
if(a%2 == 0 and a%3 == 0):
    print("a is divided by 2 and 3")  
else: print("a is not divided by 2 and 3")

age = int(input("Enter age = "))
if(age%2 == 0 and age%5 == 0 and age%3 != 0):
    print("Divided")
else: print("Not Divided")

A = int(input("Enter A = "))
if(A%2 == 0 and A%3 == 0 or A%3 == 0 and A%6 == 0):
    print("Divided")
else: print("Not Divided")

#Assignment
'''
call by value & call by reference & difference
how to see memory address in python'''