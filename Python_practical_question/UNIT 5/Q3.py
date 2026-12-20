# Q 5.3: Executive Business Analytics Dashboard — 2x2 subplots (line, scatter, bar, hist), suptitle, legends, save dashboard.png.
import numpy as np, matplotlib.pyplot as plt
m = np.arange(1, 13); rev = 100+m*12; exp = 60+m*6; prof = rev-exp; ad = 10+m*2
fig, ax = plt.subplots(2, 2, figsize=(10, 6)); fig.suptitle("Dashboard")
ax[0,0].plot(m, rev, label="Rev"); ax[0,0].plot(m, exp, label="Exp"); ax[0,0].legend()
ax[0,1].scatter(ad, prof); ax[1,0].bar(["A","B","C","D"], [40,30,20,10]); ax[1,1].hist(np.random.normal(500,100,100), bins=8)
plt.tight_layout(); plt.savefig("dashboard.png", dpi=300); print("Saved dashboard.png")
