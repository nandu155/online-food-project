from flask import Flask, request
import pickle

app = Flask(__name__)
model = pickle.load(open("model.pkl", "rb"))
cols = ['Age','Gender','Marital Status','Occupation','Monthly Income','Educational Qualifications','Family size','Customer Type','latitude','longitude','Pin code']

@app.route("/", methods=["GET","POST"])
def home():
    result = ""
    if request.method == "POST":
        data = [[float(request.form[c]) for c in cols]]
        pred = model.predict(data)[0]
        result = "Will Order Food" if pred == 1 else "Will Not Order Food"
    inputs = "".join([f"{c}: <input name='{c}' required><br><br>" for c in cols])
    return f"<h2>Online Food Delivery Prediction</h2><form method='post'>{inputs}<button>Predict</button></form><h3>{result}</h3>"

app.run(debug=True)
