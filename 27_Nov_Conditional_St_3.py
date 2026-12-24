# Find a and b are equal or not otherwise find which is bigger
a = int(input("A = "))
b = int(input("B = "))
if(a != b): 
     if(a > b): print("A is Bigger")
     else: print("B is Bigger")
else: print("A and B are equal") 

# Find total bill according to unites and per unit rate
u = int(input("Units = "))
bill = 0
if u < 150: bill = u * 7  
else:   
     if(u > 150 and u <= 200): bill = u * 10 
     else: bill = u * 15
print("Total Bill = ", bill) 