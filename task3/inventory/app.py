from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    # Sample items list to pass to the HTML template
    items = [
        {"id": 1, "name": "Wireless Mouse", "price": 25.99, "stock": 42},
        {"id": 2, "name": "Mechanical Keyboard", "price": 89.99, "stock": 15},
        {"id": 3, "name": "27-inch Monitor", "price": 299.99, "stock": 8},
        {"id": 4, "name": "USB-C Hub", "price": 19.99, "stock": 65},
    ]
    return render_template("index.html", items=items)


if __name__ == "__main__":
    app.run(debug=True)
