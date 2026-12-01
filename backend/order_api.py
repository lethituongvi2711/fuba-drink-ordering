from flask import Flask, request, jsonify

app = Flask(__name__)

# Danh sách lưu tạm đơn hàng (mô phỏng Database trước khi kết nối SQL Server)
orders_db = []


# API 1: Tạo đơn đặt nước mới (FUBA-9)
@app.route("/api/orders", methods=["POST"])
def create_order():
    data = request.get_json()
    new_order = {
        "order_id": len(orders_db) + 1,
        "customer_name": data.get("customer_name", "Khách vãng lai"),
        "items": data.get("items", []),
        "total_price": data.get("total_price", 0),
        "status": "Đang chờ xác nhận",
    }
    orders_db.append(new_order)
    return jsonify({"message": "Đặt đơn thành công!", "order": new_order}), 201


# API 2: Theo dõi trạng thái đơn hàng theo ID
@app.route("/api/orders/<int:order_id>", methods=["GET"])
def get_order_status(order_id):
    for order in orders_db:
        if order["order_id"] == order_id:
            return jsonify(order), 200
    return jsonify({"error": "Không tìm thấy đơn hàng"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
