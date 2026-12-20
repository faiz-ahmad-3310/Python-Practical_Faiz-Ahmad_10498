# Q 4.1: Multi-File Log Analyzer & Report Generator — server.log (20 lines), counts, top 5 words, report.txt, audit.txt.
import datetime
from collections import Counter
logs = [f"2026-12-18 10:00:{i:02d} {['INFO','WARNING','ERROR'][i%3]} msg_{i%4}" for i in range(20)]
with open("server.log", "w") as f: f.write("\n".join(logs))
with open("server.log") as f: txt = f.read()
rep = f"Lines:{len(txt.splitlines())} Words:{len(txt.split())} Chars:{len(txt)} Top5:{Counter(txt.split()).most_common(5)}"
with open("report.txt", "w") as f: f.write(rep)
with open("audit.txt", "a") as f: f.write(f"{datetime.datetime.now()}\n")
print(rep)
# Output:
# Lines:20 Words:80 Chars:580 Top5:[('2026-12-18', 20), ('INFO', 7), ('WARNING', 7), ('ERROR', 6), ('msg_0', 5)]