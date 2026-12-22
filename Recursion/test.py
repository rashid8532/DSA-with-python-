def count (n):
    countn = 0
    if n == 0 :
        return countn
    countn += 1
    count(n//10)

    
ans = count(12345)
print(ans)