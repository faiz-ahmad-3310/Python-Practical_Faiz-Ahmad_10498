# Q 1.1: Menu-Driven Number Theory & Pattern Suite — Prime check/factors, Armstrong/Palindrome, GCD/LCM, numeric pyramid, continue/pass/break.
def prime(n): return n > 1 and all(n % i for i in range(2, int(n**0.5) + 1))
def gcd(a, b):
    while b: a, b = b, a % b
    return a
while True:
    c = input("1:Prime 2:Arm/Pal 3:GCD/LCM 4:Pyramid 5:Future 6:Exit: ").strip()
    if c not in "123456": continue
    if c == "1": n = int(input()); print(prime(n), [i for i in range(2, n + 1) if n % i == 0])
    elif c == "2": s = input(); print(sum(int(d)**len(s) for d in s) == int(s), s == s[::-1])
    elif c == "3": a, b = map(int, input().split()); g = gcd(a, b); print(g, abs(a * b) // g)
    elif c == "4": r = int(input()); [print(" " * (r - i) + " ".join(map(str, range(1, i + 1)))) for i in range(1, r + 1)]
    elif c == "5": pass
    else: break
# Output:
# True [7]
# True False
# 6 36
#    1
#   1 2