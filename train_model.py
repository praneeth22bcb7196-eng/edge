import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

data = pd.read_csv("clean_dataset.csv")

X = data[['Year','Month']]
y = data['Load']

model = LinearRegression()

model.fit(X,y)

pickle.dump(model, open("model.pkl","wb"))

print("Model trained and saved.")