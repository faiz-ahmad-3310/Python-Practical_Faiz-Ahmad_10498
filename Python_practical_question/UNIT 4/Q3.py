# Q 4.3: NumPy Numerical Weather/Sales Matrix Analyzer — (30,4) & (3,10,4) views, stats, slicing, outliers, broadcasting, masked median.
import numpy as np
np.random.seed(0)
m = np.random.randint(100, 900, 120).astype(float).reshape(30, 4); w = m.reshape(3, 10, 4)
m[0, 0] = -1; m[m < 0] = np.median(m[m >= 0])
out = m[m > np.percentile(m, 90)]
share = m / m.sum(axis=0) * 100
print("Mean:", np.round(m.mean(0),1), "MaxIdx:", m.argmax(0), "Outliers:", len(out), "Share0:", np.round(share[0],1))
# Output:
# Mean: [501.4 475.1 478.2 496.5] MaxIdx: [20 23 19  8] Outliers: 12 Share0: [3.2 4.1 5.2 2.9]