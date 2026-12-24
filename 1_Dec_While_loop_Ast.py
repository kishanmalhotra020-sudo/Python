# 1. x <= y print in while loop
'''x = int(input("X = "))
y = int(input("Y = "))
while(x<=y):
    print(x)
    x = x + 1'''

# 2. x >= y print in reverse
'''x = int(input("X = "))
y = int(input("Y = "))
while(x >= y):
    print(x)
    x = x - 1'''

# 3. Print and get the sum of all numbers
'''x = int(input("X = "))
y = int(input("Y = "))
sum = 0
while(x <= y):
    sum = sum + x
    x = x + 1
print(f"sum is = {sum}") '''

# 4. Sum of digits of a number
x = int(input("Enter Number = "))
sum = 0 
rm = 0
while(x > 0):
    rm = x%10
    sum = sum + rm
    x = x//10
print("Sum is = ",sum)   