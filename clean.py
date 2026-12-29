import glob
import pandas as pd

df = pd.concat([pd.read_csv(f) for f in glob.glob("data/*.csv")], ignore_index=True)
before = len(df)
for col in df.select_dtypes(include=["object", "string"]):
    df[col] = df[col].str.strip()
df = df.dropna(how="all").drop_duplicates()
df.to_csv("clean.csv", index=False)
print(f"Rows before: {before}, after: {len(df)}")
