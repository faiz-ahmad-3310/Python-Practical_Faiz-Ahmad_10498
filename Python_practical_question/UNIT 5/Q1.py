# Q 5.1: End-to-End Sales Data Cleaning & Aggregation — Dedup, median/mode impute, Total_Sales, loc/iloc, groupby agg, describe.
import pandas as pd, numpy as np
df = pd.DataFrame({"Order_ID":[1,2,3,4,5,1,2],"Region":["N","S","E","W",None,"N","S"],"Cat":["T","O","T","F","T","T","O"],"Qty":[2,None,3,1,4,2,None],"Price":[100,50,200,300,150,100,50]}).drop_duplicates()
df["Region"] = df["Region"].fillna(df["Region"].mode()[0]); df["Qty"] = df["Qty"].fillna(df["Qty"].median())
df["Total_Sales"] = df["Qty"] * df["Price"]
print(df.iloc[:2].to_string(index=False), "\n", df.groupby(["Region","Cat"])["Total_Sales"].agg(["sum","mean","count"]))
# Output:
#  Order_ID Region Cat  Qty  Price  Total_Sales
#         1      N   T  2.0    100        200.0
#         2      S   O  2.5     50        125.0