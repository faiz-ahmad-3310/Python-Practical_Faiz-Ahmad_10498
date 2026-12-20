# Q 3.1: Multi-Account Banking Application — Encapsulated BankAccount, deposit/withdraw/transfer, classmethod, staticmethod.
class BankAccount:
    total, rate = 0, 4.5
    def __init__(self, acc, bal=0):
        if not self.valid(acc): raise ValueError
        self._acc, self.__bal, self.hist = acc, bal, []
        BankAccount.total += 1
    @staticmethod
    def valid(acc): return str(acc).isdigit() and len(str(acc))>=6
    @classmethod
    def set_rate(cls, r): cls.rate = r
    def deposit(self, a): self.__bal += a; self.hist.append(("D", a))
    def withdraw(self, a):
        if a > self.__bal: return False
        self.__bal -= a; self.hist.append(("W", a)); return True
    def transfer(self, t, a):
        if self.withdraw(a): t.deposit(a)
    def bal(self): return self.__bal
a1, a2 = BankAccount("100001", 500), BankAccount("100002", 100); a1.transfer(a2, 200); BankAccount.set_rate(5.0)
print(a1.bal(), a2.bal(), BankAccount.total, BankAccount.rate)
# Output:
# 300 300 2 5.0