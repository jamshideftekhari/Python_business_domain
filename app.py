from flask import Flask, render_template, request, flash
from Calculator import add, subtract, multiply, divide
from Discount_tax_calculator import calculate_discount_and_tax

app = Flask(__name__)
app.secret_key = "calculator-app-secret-key"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculator", methods=["GET", "POST"])
def calculator():
    result = None
    num1 = ""
    num2 = ""
    operation = "+"

    if request.method == "POST":
        num1 = request.form.get("num1", "")
        num2 = request.form.get("num2", "")
        operation = request.form.get("operation", "+")

        try:
            n1 = float(num1)
            n2 = float(num2)
        except ValueError:
            flash("Please enter valid numbers.", "danger")
            return render_template("calculator.html", num1=num1, num2=num2, operation=operation)

        ops = {
            "+": add,
            "-": subtract,
            "*": multiply,
            "/": divide,
        }

        if operation not in ops:
            flash("Invalid operation.", "danger")
        else:
            result = ops[operation](n1, n2)
            if isinstance(result, str):
                flash(result, "danger")
                result = None

    return render_template("calculator.html", result=result, num1=num1, num2=num2, operation=operation)


@app.route("/discount-tax", methods=["GET", "POST"])
def discount_tax():
    result = None
    price = ""
    discount_percent = ""
    tax_rate = ""

    if request.method == "POST":
        price = request.form.get("price", "")
        discount_percent = request.form.get("discount_percent", "")
        tax_rate = request.form.get("tax_rate", "")

        try:
            p = float(price)
            d = float(discount_percent)
            t = float(tax_rate)
        except ValueError:
            flash("Please enter valid numbers.", "danger")
            return render_template("discount_tax.html", price=price, discount_percent=discount_percent, tax_rate=tax_rate)

        if p < 0 or d < 0 or t < 0:
            flash("Values must not be negative.", "danger")
        else:
            discount, tax, final_price = calculate_discount_and_tax(p, d, t)
            result = {
                "original_price": p,
                "discount_amount": discount,
                "tax_amount": tax,
                "final_price": final_price,
            }

    return render_template("discount_tax.html", result=result, price=price, discount_percent=discount_percent, tax_rate=tax_rate)


if __name__ == "__main__":
    app.run(debug=True)
