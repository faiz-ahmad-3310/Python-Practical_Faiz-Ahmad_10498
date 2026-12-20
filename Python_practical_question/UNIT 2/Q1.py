# Q 2.1: Modular Retail Inventory & Billing System — Helper module logic, nested dict inventory, cart, set promos, GST, invoice.
import math, datetime
disc = lambda s: s*0.15 if s>=5000 else s*0.1 if s>=2000 else s*0.05 if s>=1000 else 0
gst = lambda a: a*0.18
inv = {"P1": {"name": "Mouse", "price": 800, "stock": 5, "cat": "Tech"}, "P2": {"name": "Pen", "price": 100, "stock": 10, "cat": "Office"}}
cart = [("P1", 2), ("P2", 1)]
sub = sum(inv[k]["price"]*q for k, q in cart)
cats = {inv[k]["cat"] for k, _ in cart}
total = math.ceil((sub - disc(sub)) + gst(sub - disc(sub)))
print(datetime.datetime.now().strftime("%F %T"), "Sub:", sub, "Total:", total, "Promo:", cats & {"Tech"})
# Output:
# 2026-12-18 19:24:00 Sub: 1700 Total: 1906 Promo: {'Tech'}