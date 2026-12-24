'''n = "RAJARAO"
i = 0
j = 1
while j <= 6:
    if n[i] == n[j]:
        print("same = ",n[i],n[j])

    if(j == 6):
        i = i+1
        j = i+1
        continue

    j = j+1'''

n = input("N = ")
i = 0
j = len(n)-1
while j >= 1:
    if n[j] == n[i]:
        print("same = ", n[i],n[j])
    
    i = i+1   
    
    if i == j:
        i = 0
        j = j-1
     

n = input("N = ")
i = 0
j = len(n)-1
while i < len(n)-1:
    if n[i] == n[j]:
        print("same = ", i,j)
    
    j = j-1   
    
    if i == j:
        j = len(n)-1
        i = i+1
     

