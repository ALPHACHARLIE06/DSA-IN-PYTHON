# Sum of ist N odd natural numbers

def SumOdd(n):
    if n<1:
        return 0
    if n==1:
        return 1
    if n%2==0:
        return SumOdd(n-1)
    else:
         return n+ SumOdd(n-2)

print(SumOdd(4))