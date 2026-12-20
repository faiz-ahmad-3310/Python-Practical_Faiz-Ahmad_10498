# Q 2.2: Functional Data Pipeline & Recursive Toolkit — Recursion (fact, fib, sum, binary search), scope counter, lambda/filter/map pipeline.
ops = 0
fact = lambda n: 1 if n<=1 else n*fact(n-1)
fib = lambda n: n if n<=1 else fib(n-1)+fib(n-2)
rsum = lambda a: 0 if not a else a[0]+rsum(a[1:])
def bsearch(a, t, l, h):
    if l>h: return -1
    m = (l+h)//2
    return m if a[m]==t else bsearch(a, t, l, m-1) if a[m]>t else bsearch(a, t, m+1, h)
nums = [-2, 1, 2, 3, 4, 5, 6]
pipe = list(map(lambda x: x**2, filter(lambda x: x%2==0, filter(lambda x: x>=0, nums))))
ops += 4
print(fact(5), [fib(i) for i in range(5)], rsum(pipe), bsearch(sorted(pipe), 16, 0, len(pipe)-1), ops)
# Output:
# 120 [0, 1, 1, 2, 3] 56 1 4