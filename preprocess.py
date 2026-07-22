import pandas as pd

data = pd.read_csv("dataset.csv")

print("Dataset Preview:")
print(data.head())

data = data.dropna()

data.to_csv("clean_dataset.csv", index=False)

print("Dataset cleaned and saved.")