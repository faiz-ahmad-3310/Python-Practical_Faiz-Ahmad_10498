# Q 3.3: OOP Library Management Capstone — Book ISBN validator, Member borrowing/fines, Library catalog/issue/return/logs.
class Book:
    def __init__(self, isbn, title, author):
        if not self.valid_isbn(isbn): raise ValueError
        self.isbn, self.title, self.author, self.avail = isbn, title, author, True
    @staticmethod
    def valid_isbn(isbn): return isbn.replace("-","").isdigit() and len(isbn.replace("-","")) in (10,13)
class Member:
    def __init__(self, name): self.name, self.books, self.fine = name, [], 0
class Library:
    days, rate = 14, 5
    @classmethod
    def set_days(cls, d): cls.days = d
    def __init__(self): self.cat, self.logs = {}, []
    def issue(self, b, m):
        if not b.avail or len(m.books)>=3: return print("Err")
        b.avail = False; m.books.append(b); self.logs.append(("issue", b.title, m.name))
    def ret(self, b, m, d):
        b.avail = True; m.books.remove(b); m.fine += max(0, d-self.days)*self.rate; self.logs.append(("ret", b.title))
b, m, l = Book("9781234567890", "Py", "Guido"), Member("Ravi"), Library()
l.issue(b, m); l.ret(b, m, 17); print(m.fine, l.logs)
# Output:
# 15 [('issue', 'Py', 'Ravi'), ('ret', 'Py')]