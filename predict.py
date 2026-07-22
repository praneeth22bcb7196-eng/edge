import pickle
import pandas as pd

model = pickle.load(open("model.pkl","rb"))

future_year = 2026

months = list(range(1,13))

data = pd.DataFrame({
    "Year":[future_year]*12,
    "Month":months
})

predictions = model.predict(data)

for m,p in zip(months,predictions):
    print("Month:",m,"Predicted Load:",round(p,2))