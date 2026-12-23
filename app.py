from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def calculate_tax(taxable):
    slabs = [(400000,0),(800000,0.05),(1200000,0.10),(1600000,0.15),(2000000,0.20),(2400000,0.25),(float("inf"),0.30)]
    tax, prev = 0, 0
    for limit, rate in slabs:
        if taxable > prev:
            tax += (min(taxable, limit) - prev) * rate
            prev = limit
    if taxable <= 1200000:
        tax = 0
    elif tax > taxable - 1200000:
        tax = taxable - 1200000
    cess = tax * 0.04
    return round(tax), round(cess), round(tax + cess)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate-income", methods=["POST"])
def calculate_income():
    data = request.get_json() or {}
    salary = float(data.get("salary", 0) or 0)
    other = float(data.get("otherIncome", 0) or 0)
    deductions = float(data.get("deductions", 0) or 0)
    if min(salary, other, deductions) < 0:
        return jsonify({"error": "Amounts cannot be negative."}), 400
    total = salary + other
    taxable = max(0, total - deductions)
    tax, cess, total_tax = calculate_tax(taxable)
    return jsonify({"total_income": total, "deductions": deductions, "taxable_income": taxable, "income_tax": tax, "cess": cess, "total_tax": total_tax})

@app.route("/assistant", methods=["POST"])
def assistant():
    msg = ((request.get_json() or {}).get("message", "")).lower().replace(",", "")
    m = re.search(r"(\d+(?:\.\d+)?)\s*(crore|cr|lakh|lac|l)?", msg)
    if not m:
        return jsonify({"reply": "Meeru mee annual income cheppandi. Example: My income is 9 lakh"})
    income = float(m.group(1))
    unit = m.group(2)
    if unit in ("lakh", "lac", "l"):
        income *= 100000
    elif unit in ("crore", "cr"):
        income *= 10000000
    tax, cess, total_tax = calculate_tax(income)
    return jsonify({"reply": f"Taxable income Rs.{income:,.0f} ki income tax Rs.{tax:,.0f}, cess Rs.{cess:,.0f}, total tax Rs.{total_tax:,.0f}."})

if __name__ == "__main__":
    app.run(debug=True)
