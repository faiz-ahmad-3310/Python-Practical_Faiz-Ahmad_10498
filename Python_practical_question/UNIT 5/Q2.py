# Q 5.2: Multi-Chart Student Performance Report — 25 students x 5 subjects, grades, save bar.png, pie.png, hist.png.
import pandas as pd, numpy as np, matplotlib.pyplot as plt
np.random.seed(1)
df = pd.DataFrame(np.random.randint(35,100,(25,5)), columns=["M","P","C","E","CS"])
df["Pct"] = df.mean(1); df["Gr"] = pd.cut(df["Pct"], [0,40,55,70,85,100], labels=["F","D","C","B","A"])
df.mean()[:5].plot(kind="bar", title="Avg"); plt.savefig("bar.png", dpi=300); plt.clf()
df["Gr"].value_counts().plot(kind="pie", autopct="%1.1f%%", explode=[0.1]+[0]*4); plt.savefig("pie.png", dpi=300); plt.clf()
df["Pct"].plot(kind="hist", bins=6); plt.savefig("hist.png", dpi=300); plt.clf()
print(df.mean()[:5].round(1).to_dict())
# Output:
# {'M': 68.4, 'P': 66.2, 'C': 64.9, 'E': 70.1, 'CS': 67.8}