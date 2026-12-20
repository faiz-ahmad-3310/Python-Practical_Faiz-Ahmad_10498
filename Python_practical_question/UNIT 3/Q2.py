# Q 3.2: University Employee & Payroll System — Employee inheritance, overridden calculate_salary(), polymorphic payroll report.
class Employee:
    def __init__(self, i, n, d, s): self.i, self.n, self.d, self.s = i, n, d, s
    def pay(self): return self.s
class FullTimeEmployee(Employee):
    def __init__(self, i, n, d, s, h, da, b): super().__init__(i, n, d, s); self.h, self.da, self.b = h, da, b
    def pay(self): return self.s + self.h + self.da + self.b
class PartTimeEmployee(Employee):
    def __init__(self, i, n, d, r, hr): super().__init__(i, n, d, 0); self.r, self.hr = r, hr
    def pay(self): return self.r * self.hr
class Intern(Employee):
    def __init__(self, i, n, d, s, f): super().__init__(i, n, d, s); self.f = f
    def pay(self): return self.s * self.f
emps = [FullTimeEmployee(1,"A","CS",50,10,5,5), PartTimeEmployee(2,"B","IT",2,30), Intern(3,"C","EC",10,0.8)]
print([(e.n, e.pay()) for e in emps], "Total:", sum(e.pay() for e in emps))
# Output:
# [('A', 70), ('B', 60), ('C', 8.0)] Total: 138.0