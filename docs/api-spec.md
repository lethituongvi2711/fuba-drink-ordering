# TÀI LIỆU ĐẶC TẢ API - FUBA DRINK ORDERING (SPRINT 2)
**Người thực hiện:** Diệp Trương (FUBA-32)

## 1. API Lấy danh sách thức uống (Menu)
- **Endpoint:** `GET /api/drinks`
- **Mô tả:** Lấy danh sách toàn bộ món nước hoặc lọc theo danh mục/từ khóa.
- **Query Params:** `category_id` (tùy chọn), `search` (tùy chọn)
- **Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Trà Sữa Trân Châu Hoàng Gia",
    "price": 35000,
    "category": "Trà sữa"
  }
]
{
  "customer_name": "Nguyễn Văn A",
  "phone": "0905123456",
  "address": "Huế",
  "items": [
    {
      "drink_id": 1,
      "size": "L",
      "toppings": ["Trân châu trắng"],
      "quantity": 1,
      "subtotal": 45000
    }
  ],
  "total_amount": 60000
}
{
  "message": "Đặt hàng thành công",
  "order_id": "ORD-2026001",
  "status": "Pending"
}
---

### 2. Copy đoạn này dán vào tab `test-cases.md` (rồi bấm `Ctrl + S` để lưu):

```markdown
# BỘ KỊCH BẢN KIỂM THỬ (TEST CASES) - SPRINT 2
**Người thực hiện:** Diệp Trương (FUBA-32)

| Mã TC | Chức năng | Các bước thực hiện | Kết quả mong đợi | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | Tìm kiếm & Lọc món | 1. Mở trang Thực đơn (`menu.html`)<br>2. Nhập từ khóa hoặc chọn danh mục | Hiển thị đúng danh sách món nước tương ứng | Pass |
| TC-02 | Tùy chỉnh Size & Topping | 1. Chọn món nước<br>2. Chọn Size L (+5.000đ) & Topping (+5.000đ)<br>3. Thêm vào giỏ | Đơn giá tự động cộng thêm 10.000đ chính xác | Pass |
| TC-03 | Thay đổi số lượng giỏ hàng | 1. Mở trang Giỏ hàng (`cart.html`)<br>2. Bấm tăng/giảm số lượng món | Tạm tính và Tổng tiền thanh toán tự động cập nhật đúng | Pass |
| TC-04 | Đặt hàng hợp lệ | 1. Nhập đầy đủ Tên, SĐT, Địa chỉ<br>2. Bấm "Tiến hành đặt đơn" | Hệ thống gọi `POST /api/orders` thành công, tạo mã đơn mới | Pass |
| TC-05 | Đặt hàng khi giỏ trống | 1. Xóa hết sản phẩm trong giỏ<br>2. Bấm "Tiến hành đặt đơn" | Hiển thị thông báo lỗi "Giỏ hàng trống", không gửi API | Pass |
| TC-06 | Theo dõi trạng thái đơn | 1. Nhập mã đơn hàng vừa tạo<br>2. Kiểm tra trạng thái | Hiển thị đúng trạng thái hiện tại của đơn hàng (`Pending`) | Pass |
Sau khi dán và lưu (Ctrl + S) cả 2 file trên VS Code xong, bạn quay lại Git Bash gõ tiếp 3 lệnh này để đẩy bài lên GitHub là hoàn thành:

Bash
git add docs/api-spec.md tests/test-cases.md
git commit -m "docs(qa): viet tai lieu dac ta api-spec.md va test cases FUBA-32"
git push origin FUBA-32