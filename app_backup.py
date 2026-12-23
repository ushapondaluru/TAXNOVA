
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate-income", methods=["POST"])
def calculate_income():

    data = request.get_json()

    salary = float(data.get("salary", 0))
    other_income = float(data.get("otherIncome", 0))
    deductions = float(data.get("deductions", 0))

    if salary < 0 or other_income < 0 or deductions < 0:
        return jsonify({"error": "Amounts cannot be negative."}), 400

    total_income = salary + other_income
    taxable_income = max(0, total_income - deductions)

    return jsonify({
        "total_income": total_income,
        "deductions": deductions,
        "taxable_income": taxable_income
    })


if __name__ == "__main__":
    app.run(debug=True)
