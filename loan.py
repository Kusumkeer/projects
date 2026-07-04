#from flask import Flask ,render_template,url_for,request
'''import joblib

app=Flask(__name__)
@app.route('/')
def index():
    return render_template("index.html")
@app.route('/predict', methods=['POST'])
def predict():
    return render_template('result.html', prediction="Loan Approved")


@app.route('/project',methods=['GET','POST'])
def predict():
    income = float(request.form['income'])
    credit_score = float(request.form['credit_score'])
    loan_amount = float(request.form['loan_amount'])
    years_employed = float(request.form['years_employed'])
    points = float(request.form['points'])

    prediction = model.predict(
        [[income, credit_score,
          loan_amount,
          years_employed,
          points]]
    )

    if prediction[0] == 1:
        result = "Loan Approved"
    else:
        result = "Loan Rejected"

    return render_template(
        "index.html",
        prediction_text=result
    )
if __name__ == "__main__":
    app.run(debug=True)
    '''
from flask import Flask, render_template, request
import joblib
model = joblib.load("model\loan_model.joblib")
app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")
@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/help")
def help():
    return render_template("help.html")

@app.route('/predict', methods=['POST'])
def predict():

    income = float(request.form['income'])
    credit_score = float(request.form['credit_score'])
    loan_amount = float(request.form['loan_amount'])
    years_employed = float(request.form['years_employed'])
    points = float(request.form['points'])
    data = [[income, credit_score, loan_amount, years_employed, points]]

    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "✅ Loan Approved"
    else:
        result = "❌ Loan Rejected"

    return render_template("result.html", prediction=result)

    # Abhi testing ke liye
    prediction = "Loan Approved"

    return render_template("result.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)