# 1.
n = int(input("N = "))
for i in range(1,n+1):
    for x in range(1,i+1):
        print(" ", end ="")
    
    for j in range(1,n+1):
        print("*", end ="")
    print(" ")

# 2.
n = int(input("N = "))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i == n or i == 1 or j == 1 or j == n:
            print("*", end ="")
        else: 
            print(" ", end = "")
    print(" ")

# 3.
n = int(input("N = "))
for i in range(1,n+1):
    t = 65
    for x in range(1,i+1):
        print(chr(t), end ="")
        t = t+1
    print(" ")

# 6.
n = int(input("N = "))
for i in range(1, n + 1):
    for x in range(n,i,-1):
        print(" ", end=" ")
    for j in range(1, i + 1):
        print("*", end=" ")
        
    print()   
