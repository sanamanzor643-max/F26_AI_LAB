
from flask import Flask, request, render_template_string
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load('best_model.pkl')

html = """
<h1>Titanic Survival Prediction</h1>

<form method="POST">
    Pclass: <input name="Pclass" type="number" required><br><br>
    Sex:
    <select name="Sex">
        <option value="male">Male</option>
        <option value="female">Female</option>
    </select><br><br>

    Age: <input name="Age" type="number" required><br><br>
    SibSp: <input name="SibSp" type="number" required><br><br>
    Parch: <input name="Parch" type="number" required><br><br>
    Fare: <input name="Fare" type="number" step="any" required><br><br>

    Embarked:
    <select name="Embarked">
        <option value="S">S</option>
        <option value="C">C</option>
        <option value="Q">Q</option>
    </select><br><br>

    <button type="submit">Predict</button>
</form>

<h2>{{ result }}</h2>
"""

@app.route('/', methods=['GET', 'POST'])
def home():

    result = ""

    if request.method == 'POST':

        data = pd.DataFrame([{
            'Pclass': int(request.form['Pclass']),
            'Sex': request.form['Sex'],
            'Age': float(request.form['Age']),
            'SibSp': int(request.form['SibSp']),
            'Parch': int(request.form['Parch']),
            'Fare': float(request.form['Fare']),
            'Embarked': request.form['Embarked']
        }])

        prediction = model.predict(data)[0]

        if prediction == 1:
            result = "Passenger Survived!"
        else:
            result = "Passenger Did Not Survive!"

    return render_template_string(html, result=result)

if __name__ == '__main__':
    app.run()
