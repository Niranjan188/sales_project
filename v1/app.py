from flask import Flask, request, jsonify

app = Flask(__name__)
sales = []

@app.route('/')
def home():
    return "Sales System v1 Running"

@app.route('/add', methods=['POST'])
def add_sale():
    data = request.json
    sales.append(data)
    return jsonify({"message": "Sale added"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)