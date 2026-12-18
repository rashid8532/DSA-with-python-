sum1 = 0
def sum_digits(a):
    if a == 0:
        return sum1
    return a % 10 + sum_digits(a//10)

print(sum_digits(1234))