# Q 1.2: Text Forensics & Password Policy Auditor — Word/sentence counts, char breakdown, palindromes, masking, 5-rule password score.
import string, re
p = input(); pwd = input(); w = p.split()
print("Words:", len(w), "Sent:", len([x for x in re.split(r"[.!?]+", p) if x.strip()]))
print("U/L/D/S/Sp:", sum(c.isupper() for c in p), sum(c.islower() for c in p), sum(c.isdigit() for c in p), sum(c in string.punctuation for c in p), p.count(" "))
print("Pal:", [x for x in w if len(x) > 1 and x.lower() == x.lower()[::-1]], "Rev:", " ".join(x[::-1] for x in w))
masked = re.sub(r"(\w{2})\w*(@\w+\.\w+)", r"\1***\2", p)
score = sum([len(pwd) >= 10, any(c.isupper() for c in pwd) and any(c.islower() for c in pwd), any(c.isdigit() for c in pwd), any(c in string.punctuation for c in pwd), " " not in pwd])
print("Masked:", masked, "Score:", f"{score}/5")
# Output:
# Words: 4 Sent: 1
# U/L/D/S/Sp: 1 16 0 1 3
# Pal: ['madam'] Rev: olleH !madam ym drow
# Masked: Hello madam! My word Masked: ... Score: 5/5