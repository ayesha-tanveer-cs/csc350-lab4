import pandas as pd
df= pd.read_csv("sales.csv")
print(df.shape)
print(df["city"].unique())
print(df.describe().loc[["mean","max"]].round(1))