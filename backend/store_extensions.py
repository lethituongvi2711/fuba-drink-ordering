import json
import sqlite3
from functools import wraps
from flask import jsonify, request


def init_extensions_db(db_path) -> None:
    conn = sqlite3.connect(str(db_path))
    try:
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS ingredients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                unit TEXT NOT NULL,
                stock_qty REAL NOT NULL DEFAULT 0,
                min_threshold REAL NOT NULL DEFAULT 10
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS store_config (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                store_name TEXT NOT NULL DEFAULT 'Fuba Drink Ordering',
                default_shipping_fee REAL NOT NULL DEFAULT 15000,
                opening_hours TEXT NOT NULL DEFAULT '07:00 - 22:00',
                low_stock_alert_enabled INTEGER NOT NULL DEFAULT 1
            )
            """
        )
        cur.execute(
            """
            INSERT OR IGNORE INTO store_config (
                id, store_name, default_shipping_fee, opening_hours, low_stock_alert_enabled
            ) VALUES (1, 'Fuba Drink Ordering', 15000, '07:00 - 22:00', 1)
            """
        )
        seed = [
            ("Tra den", "g", 1000, 200),
            ("Sua dac", "ml", 1500, 300),
            ("Tran chau", "g", 800, 150),
            ("Ca phe hat", "g", 600, 120),
        ]
        for name, unit, qty, threshold in seed:
            cur.execute(
                """
                INSERT OR IGNORE INTO ingredients (name, unit, stock_qty, min_threshold)
                VALUES (?, ?, ?, ?)
                """,
                (name, unit, qty, threshold),
            )
        conn.commit()
    finally:
        conn.close()


def require_role(*allowed_roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            role = (request.headers.get("X-Staff-Role") or "customer").strip().lower()
            if role not in allowed_roles:
                return jsonify({"error": "Forbidden", "required_roles": list(allowed_roles)}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator


def register_extension_routes(app, get_db_conn):
    @app.get("/api/inventory")
    @require_role("admin", "staff")
    def get_inventory():
        conn = get_db_conn()
        try:
            rows = conn.execute(
                "SELECT id, name, unit, stock_qty, min_threshold FROM ingredients ORDER BY name"
            ).fetchall()
        finally:
            conn.close()
        items = [
            {
                "id": r["id"],
                "name": r["name"],
                "unit": r["unit"],
                "stock_qty": r["stock_qty"],
                "min_threshold": r["min_threshold"],
                "is_low": r["stock_qty"] <= r["min_threshold"],
            }
            for r in rows
        ]
        return jsonify({
            "ingredients": items,
            "low_stock_alerts": [i for i in items if i["is_low"]],
        })

    @app.post("/api/inventory/restock")
    @require_role("admin")
    def restock_inventory():
        data = request.get_json(silent=True) or {}
        name = (data.get("name") or "").strip()
        try:
            qty = float(data.get("quantity", 0))
        except (TypeError, ValueError):
            return jsonify({"error": "quantity must be numeric"}), 400
        if not name or qty <= 0:
            return jsonify({"error": "name and positive quantity are required"}), 400
        conn = get_db_conn()
        try:
            cur = conn.execute(
                "UPDATE ingredients SET stock_qty = stock_qty + ? WHERE name = ?",
                (qty, name),
            )
            if cur.rowcount == 0:
                return jsonify({"error": "Ingredient not found"}), 404
            conn.commit()
            r = conn.execute(
                "SELECT id, name, unit, stock_qty, min_threshold FROM ingredients WHERE name = ?",
                (name,),
            ).fetchone()
        finally:
            conn.close()
        return jsonify({
            "id": r["id"],
            "name": r["name"],
            "unit": r["unit"],
            "stock_qty": r["stock_qty"],
            "min_threshold": r["min_threshold"],
        })

    @app.get("/api/reports/summary")
    @require_role("admin", "staff")
    def report_summary():
        conn = get_db_conn()
        try:
            cols = [c[1] for c in conn.execute("PRAGMA table_info(orders)").fetchall()]
            rev_col = "total_price" if "total_price" in cols else ("total" if "total" in cols else None)
            sql = (
                f"SELECT COUNT(*) AS cnt, COALESCE(SUM({rev_col}), 0) AS rev FROM orders"
                if rev_col else "SELECT COUNT(*) AS cnt, 0 AS rev FROM orders"
            )
            row = conn.execute(sql).fetchone()
            item_rows = conn.execute("SELECT * FROM orders").fetchall()
        finally:
            conn.close()
        order_count = row["cnt"]
        total_revenue = float(row["rev"] or 0)
        top_map = {}
        for r in item_rows:
            keys = r.keys()
            raw = r["items"] if "items" in keys else None
            if not raw:
                continue
            try:
                items = json.loads(raw)
            except Exception:
                continue
            for it in items:
                nm = it.get("name", "Unknown")
                q = int(it.get("quantity", 1))
                pr = float(it.get("price", 0))
                top_map.setdefault(nm, {"name": nm, "quantity": 0, "revenue": 0.0})
                top_map[nm]["quantity"] += q
                top_map[nm]["revenue"] += q * pr
        top_items = sorted(top_map.values(), key=lambda x: x["quantity"], reverse=True)[:5]
        return jsonify({
            "order_count": order_count,
            "total_revenue": total_revenue,
            "average_order_value": (total_revenue / order_count) if order_count else 0.0,
            "top_items": top_items,
        })

    @app.get("/api/config")
    def get_config():
        conn = get_db_conn()
        try:
            r = conn.execute(
                "SELECT store_name, default_shipping_fee, opening_hours, low_stock_alert_enabled FROM store_config WHERE id = 1"
            ).fetchone()
        finally:
            conn.close()
        return jsonify({
            "store_name": r["store_name"],
            "default_shipping_fee": r["default_shipping_fee"],
            "opening_hours": r["opening_hours"],
            "low_stock_alert_enabled": bool(r["low_stock_alert_enabled"]),
        })

    @app.put("/api/config")
    @require_role("admin")
    def update_config():
        data = request.get_json(silent=True) or {}
        conn = get_db_conn()
        try:
            curr = conn.execute(
                "SELECT store_name, default_shipping_fee, opening_hours, low_stock_alert_enabled FROM store_config WHERE id = 1"
            ).fetchone()
            sn = (data.get("store_name") or curr["store_name"]).strip()
            sh = float(data.get("default_shipping_fee", curr["default_shipping_fee"]))
            oh = (data.get("opening_hours") or curr["opening_hours"]).strip()
            al = 1 if data.get("low_stock_alert_enabled", bool(curr["low_stock_alert_enabled"])) else 0
            conn.execute(
                """
                UPDATE store_config
                SET store_name = ?, default_shipping_fee = ?, opening_hours = ?, low_stock_alert_enabled = ?
                WHERE id = 1
                """,
                (sn, sh, oh, al),
            )
            conn.commit()
        finally:
            conn.close()
        return get_config()