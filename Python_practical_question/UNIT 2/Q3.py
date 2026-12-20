# Q 2.3: Fault-Tolerant Scientific Calculator & Logger — math ops, NegativeSqrtError, try/except/else/finally, history log.
import math
class NegativeSqrtError(Exception): pass
hist = []
def calc(op, a, b=0):
    try:
        if op == "sqrt" and a < 0: raise NegativeSqrtError("Negative sqrt")
        r = {"add":a+b,"sub":a-b,"mul":a*b,"div":a/b,"pow":math.pow(a,b),"sqrt":math.sqrt(a),"log":math.log10(a),"sin":math.sin(math.radians(a))}[op]
    except Exception as e: print("Err:", type(e).__name__)
    else: hist.append(r); print("Res:", round(r, 4))
    finally: print("Audit: OK")
calc("add", 5, 3); calc("div", 5, 0); calc("sqrt", -1)
# Output:
# Res: 8
# Audit: OK
# Err: ZeroDivisionError
# Audit: OK
# Err: NegativeSqrtError
# Audit: OK