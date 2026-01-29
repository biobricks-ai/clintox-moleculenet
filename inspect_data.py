import pandas as pd
df = pd.read_parquet("brick/clintox.parquet")
print(df.head())
print(df['CT_TOX'].value_counts())
print(df['FDA_APPROVED'].value_counts())
