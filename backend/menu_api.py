import json
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)
DATA_FILE = Path(__file__).parent / "menu_data.json"

DEFAULT_CATEGORIES = [
    {"id": 1, "name": "Trà sữa"},
    {"id": 2, "name": "Trà trái cây"},
    {"id": 3, "name": "Cà phê"},
]

DEFAULT_DRINKS = [
    {"id": 1, "name": "Trà sữa trân châu đường đen", "category_id": 1, "price": 35000},
    {"id": 2, "name": "Trà sữa Matcha kem cheese", "category_id": 1, "price": 42000},
    {"id": 3, "name": "Trà đào cam sả", "category_id": 2, "price": 32000},
    {"id": 4, "name": "Bạc xỉu đá", "category_id": 3, "price": 29000},
]


def load_data():
    if not DATA_FILE.exists():
        data = {"categories": DEFAULT_CATEGORIES, "drinks": DEFAULT_DRINKS}
        save_data(data)
        return data
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


@app.route("/api/categories", methods=["GET", "OPTIONS"])
def get_categories():
    if request.method == "OPTIONS":
        return "", 204
    data = load_data()
    return jsonify(data["categories"]), 200


@app.route("/api/drinks", methods=["GET", "POST", "OPTIONS"])
def drinks_collection():
    if request.method == "OPTIONS":
        return "", 204

    data = load_data()
    drinks = data["drinks"]

    if request.method == "GET":
        category_id = request.args.get("category_id", type=int)
        keyword = request.args.get("search", default="", type=str).strip().lower()

        results = drinks
        if category_id:
            results = [d for d in results if d["category_id"] == category_id]
        if keyword:
            results = [d for d in results if keyword in d["name"].lower()]
        return jsonify(results), 200

    body = request.get_json(silent=True) or {}
    name = (body.get("name") or "").strip()
    price = body.get("price")
    category_id = body.get("category_id", 1)

    if not name or price is None:
        return jsonify({"error": "Thiếu name hoặc price"}), 400

    next_id = max([d.get("id", 0) for d in drinks], default=0) + 1
    new_drink = {
        "id": next_id,
        "name": name,
        "category_id": int(category_id),
        "price": int(price),
    }
    drinks.append(new_drink)
    save_data(data)
    return jsonify(new_drink), 201


@app.route("/api/drinks/<int:drink_id>", methods=["PUT", "DELETE", "OPTIONS"])
def drink_item(drink_id):
    if request.method == "OPTIONS":
        return "", 204

    data = load_data()
    drinks = data["drinks"]

    if request.method == "PUT":
        body = request.get_json(silent=True) or {}
        for item in drinks:
            if item["id"] == drink_id:
                if "name" in body and str(body["name"]).strip():
                    item["name"] = str(body["name"]).strip()
                if "category_id" in body and body["category_id"] is not None:
                    item["category_id"] = int(body["category_id"])
                if "price" in body and body["price"] is not None:
                    item["price"] = int(body["price"])
                save_data(data)
                return jsonify(item), 200
        return jsonify({"error": "Không tìm thấy món"}), 404

    new_drinks = [d for d in drinks if d["id"] != drink_id]
    if len(new_drinks) == len(drinks):
        return jsonify({"error": "Không tìm thấy món"}), 404
    data["drinks"] = new_drinks
    save_data(data)
    return jsonify({"message": "Đã xóa món", "id": drink_id}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
