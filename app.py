from flask import Flask, render_template, request

app = Flask(__name__)

menu = {
    "Coffee": 50,
    "Tea": 30,
    "Burger": 120,
    "Sandwich": 80,
    "Pizza": 200
}

@app.route('/')
def index():
    return render_template("index.html", menu=menu)

@app.route('/bill', methods=['POST'])
def bill():
    total = 0
    order = {}

    for item in menu:
        qty = request.form.get(item)
        if qty and int(qty) > 0:
            price = menu[item] * int(qty)
            order[item] = (qty, price)
            total += price

    return render_template("bill.html", order=order, total=total)

if __name__ == '__main__':
    app.run(debug=True)