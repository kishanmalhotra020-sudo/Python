# 1.
'''i = int(input("Enter Number = "))
if i%2 ==0 :
    print("Even")
else: print("Odd") '''

# 2.
'''a = int(input("Enter A = "))
b = int(input("Enter B = "))
c = int(input("Enter C = "))
if a == b and a == c and b == c: print("Equal")
else :
    if(a > b and a > c): print("A is bigger")
    elif(b > a and b > c): print("B is bigger")
    else: print("C is bigger")'''

# 3.
'''year = int(input("Year = "))
if ((year%4 == 0 and year%100 != 0) or year%400 == 0): print("Leap Year")
else : print("Not Leap Year")'''

# 4.
'''m = int(input("Marks = "))
if m >= 90: print("Grade A")
elif m >= 80: print("Grade B")
elif m >= 70: print("Grade C")
elif m >= 60: print("Grade D")
else: print("Fail")'''

# 5.
'''ch = input("Character = ")
if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u': print("Vowel")
else : print("Consonants")'''

# 6.
'''a = int(input("Enter A = "))
b = int(input("Enter b = "))
op = input("Operator = ")
if op == '+': print("Result = ",a+b)
elif op == '-': print("Result = ",a-b)
elif op == '*': print("Result = ",a*b)
elif op == '/': print("Result = ",a/b)'''

# 7.
'''a = int(input("Enter Number = "))
if a > 0: print("Positive")
elif a < 0: print("Negative")
else: print("Zero")'''

# 8.
'''username = input("Enter Username = ")
password = int(input("Enter Password = "))
if username == 'admin' and password == 1234: print("Login Successful")
else : print("Login Failed")'''

# 9.
'''a = input("Enter A = ")
b = input("Enter B = ")
c = input("Enter C = ")
if  a + b > c and b + c > a and a + c > b: print("Valid")
else: print("Not Valid")'''

# 10.
'''w = float(input("Weight(kg) = "))
h = float(input("Height(m) = "))
bmi = w/(h**2)
print("BMI = ", bmi)
if bmi >= 30 : print("Obesity")
elif 25 <= bmi <= 29.9: print("Overweight")
elif 18.5 <= bmi <= 24.9: print("Normal weight")
else : print ("Underweight")'''

# 11.
'''p = int(input("price = "))
d = float(0)
dp = float(0)
fp = float(0)   
if p > 1000: d = 10
elif 500 <= p <= 1000: d = 5
else : print("No Discount")
dp = p * d / 100
print("Discounted Price = ", dp)
fp  =  p - dp
print("Final Price = ",fp)'''

# 12.
'''ch = input("Month = ")
if ch == 'January'or ch == 'March'or  ch == 'May'or ch == 'July' or ch == 'August' or ch == 'October' or ch == 'December': print("31 Days")
elif ch == 'february': print("29 Days")
else : print("30 Days")'''

# 14.
'''a = int(input("Age = "))
if a<=1: print("infant")
elif a<=4: print("Toddler")
elif a <= 12: print("Child")
elif a <= 19: print("Teenager")
elif a <= 59: print("Adult")
else : print("Senior")'''

# 15.
'''d = int(input("Day = "))
if d == 1: print("Monday")
elif d == 2: print("Tuesday")
elif d == 3: print("Wednesday")
elif d == 4: print("Thursday")
elif d == 5: print("Friday")
elif d == 6: print("Saturday")
elif d == 7: print("Sunday")
else : print("Day Not Exist")'''