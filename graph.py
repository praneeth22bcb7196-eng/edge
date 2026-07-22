import pandas as pd
import pickle
import matplotlib.pyplot as plt

model = pickle.load(open("model.pkl","rb"))

year = 2026
months = list(range(1,13))

data = pd.DataFrame({
    "Year":[year]*12,
    "Month":months
})

predictions = model.predict(data)

plt.plot(months,predictions)

plt.xlabel("Month")
plt.ylabel("Predicted Electricity Load")
plt.title("Smart Grid Load Prediction for 2026")

plt.show()