import json
import os
from flask import Flask, jsonify, request


app = Flask(__name__)
DATA_PATH = os.path.join("data", "customer.json")


with open(DATA_PATH, "r") as f:
    customers = json.load(f)


@app.route("/api/customers", methods=["GET"])
def get_customers():
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))
    start = (page - 1) * limit
    end = start + limit

    data = customers[start:end]
    return jsonify({
        "data": data,
        "total": len(customers),
        "page": page,
        "limit": limit
    })


@app.route("/api/customers/<int:customer_id>", methods=["GET"])
def get_customer(customer_id):
    for customer in customers:
        if customer["id"] == customer_id:
            return jsonify(customer)
        
    return jsonify({"error": "Customer not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)