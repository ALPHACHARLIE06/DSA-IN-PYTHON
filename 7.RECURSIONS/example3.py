# Sum of sum of squares of first n natural numbers

def SumSq(n):
    if n==0:
        return 0
    return n*n + SumSq(n-1)

print(SumSq(5))