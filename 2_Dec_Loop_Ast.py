# 1. 1 to n print
'''n = int(input("N = "))
i = 1
while i <= n: 
    print(i)
    i = i+1'''

# 2. n to 1 print
'''n = int(input("N = "))
i = 1
while i <= n: 
    print(n)
    n = n-1'''

# 3. a to z print
'''i = 0x0061  
n = 0x007A  
print(type(i))
while i <= n:
    print(chr(i))
    i = i + 1'''

# 4. print Even
'''n = int(input("N = "))
i = 1
while i <= n:
    if i%2 == 0:
       print(i)

i = i+1  '''

# LCM
'''a = 12
b = 15
i = 2
while(a%i == 0 and b%i == 0):
 if i%a == 0 and i%b == 0:
    print(i)
 i = i+1'''

# sum of odd
'''i = 1
n = int(input("N = "))
sum = 0
while i <= n:
    if i%2 != 0:
        sum = sum + i

    i = i+1    
print(sum)'''

# 
n = 200
c = 0
rm = 0
rev = 0
while n > 0:
    rm = n%10
    rev = rev + rm
    n = n/10

print(rev)