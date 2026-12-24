# Conditional Statement Assignment
a = int(input("Enter A = "))
if(a%2 == 0): print("Divided by 2")
elif(a%3 == 0): print("Divided by 3")
else: print("Not Divided by 2 or 3")

a = int(input("Enter A = "))
if(a%2 == 0 and a%4 == 0): print("A is divided by 2 and 4")
elif(a%2 == 0 and a%3 == 0): print("A is divided by 2 and 3")
elif(a%2 == 0): print("A is divided by 2") # *else can't have condition in python*

age = int(input("Enter Age = "))
if(age < 12 and age > 3): print("Age is below 12")
elif(age >= 12 and age < 27): print("Age is below 27")
else: print("Age Is Not Qualified")      