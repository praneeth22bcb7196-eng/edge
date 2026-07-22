from flask import Flask, render_template
import pickle
import pandas as pd

app = Flask(__name__)

model = pickle.load(open("model.pkl","rb"))

@app.route("/")
def home():

    year = 2026
    months = list(range(1,13))

    data = pd.DataFrame({
        "Year":[year]*12,
        "Month":months
    })

    predictions = model.predict(data)

    predictions = [round(p,2) for p in predictions]

    total_load = round(sum(predictions),2)
    peak_load = max(predictions)
    avg_load = round(total_load/12,2)

    return render_template(
        "index.html",
        months=months,
        predictions=predictions,
        total=total_load,
        peak=peak_load,
        avg=avg_load,
        table=list(zip(months,predictions))
    )

if __name__ == "__main__":
    app.run(debug=True)