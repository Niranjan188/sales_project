from flask import Flask, request, jsonify

app = Flask(__name__)
sales = []

@app.route('/')
def home():
    return "Sales System v3 Running"

@app.route('/add', methods=['POST'])
def add_sale():
    data = request.json
    sales.append(data)
    return jsonify({"message": "Sale added"}), 201

@app.route('/view', methods=['GET'])
def view_sales():
    return jsonify(sales)

@app.route('/total', methods=['GET'])
def total():
    total_amount = sum(item.get('amount', 0) for item in sales)
    return jsonify({"total": total_amount})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)