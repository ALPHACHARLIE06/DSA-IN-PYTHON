# sum of ist n natural numbers
def SumN(n):
    if n==0:
        return 0
    return n+SumN(n-1)

print(SumN(5))