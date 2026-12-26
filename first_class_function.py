# first class function
def test():
    print("15")

x = test
x()
y = [1,2,3,test]
y[-1]()
z = y[-1]
z()


# first class function 3rd property
def test(x,y):
    print(x,y)
    print(x(y))

test(len,"Python")  #counting characters of y

def square(n):
    return(n*n)

def cube(a,b):
    print("a :",a,"b :",b)
    print(a(b) * b)

cube( square, 5)



