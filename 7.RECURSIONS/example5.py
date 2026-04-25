# generate fibonacci series

def fiboSeries(n,a=0, b=1):
    if n==0:
        return
    print(a)
    return fiboSeries(n-1, b, a+b)

print(fiboSeries(10))
# updated fibo series
def fiboSeries(n, a=0, b=1):
    if n == 0:
        return
    print(a)
    fiboSeries(n-1, b, a+b)

fiboSeries(10)