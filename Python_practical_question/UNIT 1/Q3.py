# Q 1.3: Immutable Student Gradebook Analytics — Nested tuple gradebook, totals, grades, topper/lowest, subject averages, rankings.
n = int(input())
data = tuple((input(), input(), tuple(map(float, input().split()))) for _ in range(n))
res = [(sum(m)/4, name, sum(m), all(x >= 40 for x in m)) for _, name, m in data]
for r, name, m in data:
    pct = sum(m)/4
    g = "A" if pct>=85 else "B" if pct>=70 else "C" if pct>=55 else "D" if pct>=40 else "F"
    print(r, name, sum(m), pct, g)
ranked = sorted(res, reverse=True)
avgs = [round(sum(x[2][i] for x in data)/n, 2) for i in range(4)]
print("Top:", ranked[0][1], "Low:", ranked[-1][1], "Avg:", avgs, "Pass:", sum(x[3] for x in res), "Rank:", tuple(x[1] for x in ranked))
# Output:
# 1 Amit 340.0 85.0 A
# 2 Neha 240.0 60.0 C
# Top: Amit Low: Neha Avg: [72.5, 72.5, 72.5, 72.5] Pass: 2 Rank: ('Amit', 'Neha')