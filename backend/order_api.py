import json
import sqlite3
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)

try:
    from backend.store_extensions import init_extensions_db, register_extension_routes
except ImportError:
    from store_extensions import init_extensions_db, register_extension_routes


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "fuba_orders.db"

VOUCHERS_SEED = [
    ("FUBA10", "percent", 10.0, 0.0, 1),
    ("GIAM20K", "fixed", 20000.0, 50000.0, 1),
    ("FREESHIP15", "fixed", 15000.0, 30000.0, 1),
]


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS vouchers (
                code TEXT PRIMARY KEY,
                discount_type TEXT NOT NULL,
                discount_value REAL NOT NULL,
                min_subtotal REAL NOT NULL DEFAULT 0,
                active INTEGER NOT NULL DEFAULT 1
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                phone_number TEXT NOT NULL DEFAULT '',
                subtotal REAL NOT NULL DEFAULT 0,
                voucher_code TEXT,
                discount_amount REAL NOT NULL DEFAULT 0,
                total_amount REAL NOT NULL DEFAULT 0,
                order_status TEXT NOT NULL DEFAULT 'Đang chờ xác nhận',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS order_items (
                detail_id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                item_json TEXT NOT NULL,
                FOREIGN KEY (order_id) REFERENCES orders(order_id)
            )
            """
        )
        conn.executemany(
            """
            INSERT OR IGNORE INTO vouchers (code, discount_type, discount_value, min_subtotal, active)
            VALUES (?, ?, ?, ?, ?)
            """,
            VOUCHERS_SEED,
        )
        conn.commit()


def calculate_discount(conn, code, subtotal):
    if not code:
        return None, 0.0, None

    normalized = code.strip().upper()
    row = conn.execute(
        "SELECT * FROM vouchers WHERE code = ? AND active = 1",
        (normalized,),
    ).fetchone()
    if not row:
        return None, 0.0, "Mã giảm giá không hợp lệ hoặc đã hết hiệu lực"

    min_subtotal = float(row["min_subtotal"])
    if subtotal < min_subtotal:
        return (
            None,
            0.0,
            f"Đơn hàng cần tối thiểu {int(min_subtotal):,}đ để áp dụng {normalized}",
        )

    if row["discount_type"] == "percent":
        discount = subtotal * (float(row["discount_value"]) / 100.0)
    else:
        discount = float(row["discount_value"])

    discount = min(discount, subtotal)
    return normalized, float(round(discount)), None


def serialize_order(conn, order_row):
    item_rows = conn.execute(
        "SELECT item_json FROM order_items WHERE order_id = ? ORDER BY detail_id ASC",
        (order_row["order_id"],),
    ).fetchall()
    items = [json.loads(r["item_json"]) for r in item_rows]
    total_price = float(order_row["total_amount"])
    return {
        "order_id": order_row["order_id"],
        "customer_name": order_row["customer_name"],
        "phone_number": order_row["phone_number"],
        "items": items,
        "subtotal": float(order_row["subtotal"]),
        "voucher_code": order_row["voucher_code"],
        "discount_amount": float(order_row["discount_amount"]),
        "total_amount": total_price,
        "total_price": total_price,
        "status": order_row["order_status"],
        "created_at": order_row["created_at"],
    }


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@app.route("/api/vouchers/validate", methods=["POST", "OPTIONS"])
def validate_voucher():
    if request.method == "OPTIONS":
        return "", 204
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")
    subtotal = float(data.get("subtotal", 0) or 0)

    with get_conn() as conn:
        applied_code, discount, error = calculate_discount(conn, code, subtotal)
        if error:
            return jsonify({"valid": False, "error": error}), 400
        final_total = max(0.0, subtotal - discount)
        return jsonify(
            {
                "valid": True,
                "voucher_code": applied_code,
                "subtotal": subtotal,
                "discount_amount": discount,
                "total_price": final_total,
            }
        ), 200


@app.route("/api/orders", methods=["POST", "OPTIONS"])
def create_order():
    if request.method == "OPTIONS":
        return "", 204
    data = request.get_json(silent=True) or {}
    customer_name = data.get("customer_name", "Khách vãng lai")
    phone_number = str(data.get("phone_number", "") or "")
    items = data.get("items", [])

    raw_subtotal = data.get("subtotal", data.get("total_price", 0))
    subtotal = float(raw_subtotal or 0)
    voucher_code_input = data.get("voucher_code")

    with get_conn() as conn:
        applied_code, discount, error = calculate_discount(
            conn, voucher_code_input, subtotal
        )
        if voucher_code_input and error:
            return jsonify({"error": error}), 400

        final_total = max(0.0, subtotal - discount)
        cursor = conn.execute(
            """
            INSERT INTO orders (
                customer_name, phone_number, subtotal,
                voucher_code, discount_amount, total_amount, order_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                customer_name,
                phone_number,
                subtotal,
                applied_code,
                discount,
                final_total,
                "Đang chờ xác nhận",
            ),
        )
        order_id = cursor.lastrowid
        for item in items:
            conn.execute(
                "INSERT INTO order_items (order_id, item_json) VALUES (?, ?)",
                (order_id, json.dumps(item, ensure_ascii=False)),
            )
        conn.commit()

        row = conn.execute(
            "SELECT * FROM orders WHERE order_id = ?", (order_id,)
        ).fetchone()
        new_order = serialize_order(conn, row)

    return jsonify({"message": "Đặt đơn thành công!", "order": new_order}), 201


@app.route("/api/orders/<int:order_id>", methods=["GET"])
def get_order_status(order_id):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM orders WHERE order_id = ?", (order_id,)
        ).fetchone()
        if not row:
            return jsonify({"error": "Không tìm thấy đơn hàng"}), 404
        return jsonify(serialize_order(conn, row)), 200


init_db()




init_extensions_db(DB_PATH)
register_extension_routes(app, get_conn)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
