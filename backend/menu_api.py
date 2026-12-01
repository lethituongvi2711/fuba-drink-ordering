from flask import Flask, request, jsonify

app = Flask(__name__)

# Dữ liệu mẫu danh mục & đồ uống Fuba (mô phỏng trước khi nối SQL Server)
categories_db = [
    {"id": 1, "name": "Trà sữa"},
    {"id": 2, "name": "Trà trái cây"},
    {"id": 3, "name": "Cà phê"},
]

drinks_db = [
    {"id": 1, "name": "Trà sữa trân châu đường đen", "category_id": 1, "price": 35000},
    {"id": 2, "name": "Trà sữa Matcha kem cheese", "category_id": 1, "price": 42000},
    {"id": 3, "name": "Trà đào cam sả", "category_id": 2, "price": 32000},
    {"id": 4, "name": "Bạc xỉu đá", "category_id": 3, "price": 29000},
]


# API 1: Lấy danh sách danh mục
@app.route("/api/categories", methods=["GET"])
def get_categories():
    return jsonify(categories_db), 200


# API 2: Lấy danh sách đồ uống (hỗ trợ lọc theo danh mục & tìm kiếm tên món)
@app.route("/api/drinks", methods=["GET"])
def get_drinks():
    category_id = request.args.get("category_id", type=int)
    keyword = request.args.get("search", default="", type=str).lower()

    results = drinks_db
    if category_id:
        results = [d for d in results if d["category_id"] == category_id]
    if keyword:
        results = [d for d in results if keyword in d["name"].lower()]

    return jsonify(results), 200


if __name__ == "__main__":
    app.run(debug=True, port=5001)
