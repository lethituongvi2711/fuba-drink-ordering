# TÀI LIỆU ĐẶC TẢ BẢNG TOPPING & API GIỎ HÀNG / ĐẶT ĐƠN (FUBA-25)

## 1. Thiết kế Bảng Topping (`Toppings`)
Dùng để lưu trữ các loại topping thêm vào đồ uống (Trân châu, Pudding, Thạch...).

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả |
| :--- | :--- | :--- | :--- |
| `topping_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Mã định danh topping |
| `topping_name` | VARCHAR(100) | NOT NULL | Tên topping (VD: Trân châu trắng) |
| `price` | DECIMAL(10, 2) | NOT NULL, DEFAULT 0 | Giá bán thêm (VNĐ) |
| `is_available` | BOOLEAN | DEFAULT TRUE | Trạng thái còn hàng (True/False) |

---

## 2. Đặc tả API Giỏ hàng & Đặt đơn

### 2.1. Lấy danh sách Topping
- **Endpoint:** `GET /api/toppings`
- **Mô tả:** Trả về danh sách các topping đang có sẵn để hiển thị trên giao diện chọn món.
- **Response (200 OK):**
json
{
"status": "success",
"data": [
{ "topping_id": 1, "topping_name": "Trân châu trắng", "price": 5000 },
{ "topping_id": 2, "topping_name": "Pudding trứng", "price": 7000 }
]
}


### 2.2. Thêm món vào Giỏ hàng
- **Endpoint:** `POST /api/cart/items`
- **Mô tả:** Thêm một đồ uống kèm tùy chỉnh (Size, Mức đá, Mức đường, Topping) vào giỏ hàng.
- **Request Body:**
json
{
"product_id": 101,
"quantity": 1,
"size": "L",
"ice_level": "70%",
"sugar_level": "50%",
"topping_ids": [1, 2]
}

- **Response (201 Created):**
json
{
"status": "success",
"message": "Đã thêm sản phẩm vào giỏ hàng",
"cart_total": 52000
}


### 2.3. Tạo đơn hàng mới (Đặt đơn)
- **Endpoint:** `POST /api/orders`
- **Mô tả:** Chốt giỏ hàng và tạo đơn hàng mới trên hệ thống.
- **Request Body:**
json
{
"customer_name": "Nguyễn Văn A",
"phone": "0905123456",
"delivery_address": "123 Lê Lợi, TP. Huế",
"note": "Giao giờ hành chính",
"items": [
{
"product_id": 101,
"quantity": 1,
"size": "L",
"topping_ids": [1, 2],
"subtotal": 52000
}
],
"total_amount": 67000
}

- **Response (201 Created):**
json
{
"status": "success",
"order_id": "ORD-20261201-01",
"order_status": "PENDING"
}

