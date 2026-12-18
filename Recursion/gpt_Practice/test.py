print("1 to n ")
print(" ")
def oneToN(n):
    if n == 0:
        return 1
    oneToN(n-1) 
    print(n)
oneToN(5)


print(" ")
print("n to 1 ")
print(" ")
def nToOne(n):
    if n == 0:
        return 1
    print(n)
    oneToN(n-1) 
oneToN(5)

print(" ")
print("sum of n numbers ")
print(" ")

def Sum(n):
    if n == 1:
        return 1
    return n + Sum(n-1)
total = Sum(5)
print(total)

print(" ")
print("fectorial of n numbers ")
print(" ")

def fect(n):
    if n == 1:
        return 1
    return n * fect(n-1)
total = fect(5)
print(total)

print(" ")
print("X to the Power n")
print(" ")

def myPow (x,n):
    if n == 1:
        return x * 1
    return x * myPow(x,n-1)
total = myPow(2,5)
print(total)

