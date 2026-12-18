# febunachi

def febunachi(n):
    if n == 0 or n == 1:
        return n
    return febunachi(n-1) + febunachi(n-2)

x = "Rashid"
print(febunachi(6))


# this is tribonacci
def tribonacci(n):
    if n == 0:
        return n
    if n == 1 or n == 2:
            return 1
    return tribonacci(n-1) + tribonacci(n-2) + tribonacci(n-3)


print(tribonacci(5))