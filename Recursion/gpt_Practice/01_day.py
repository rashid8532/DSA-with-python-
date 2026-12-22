def product_digit(n):
    if n == 0:
        return 1
    return n%10 * product_digit(n//10)

print(product_digit(205))


# Write a recursive function that counts the number of zeros in a positive integer.

def count_zeros(n):
    if n == 0:
        return 0
    z = n % 10 
    if z == 0:
        return 1 + count_zeros(n//10)
    else:
        return count_zeros(n//10)

print(count_zeros(000000))

