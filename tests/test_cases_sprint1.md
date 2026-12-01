# KỊCH BẢN KIỂM THỬ (TEST CASES) - SPRINT 1
**Dự án:** Fuba Drink Ordering  
**Người thực hiện:** Diệp (QA/Tester)  
**Phạm vi:** Thực đơn (FUBA-7), Tùy chỉnh Size/Topping & Giỏ hàng (FUBA-8)

| Mã TC | Tên chức năng | Các bước thực hiện | Kết quả mong đợi (Expected Result) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Hiển thị thực đơn | 1. Mở trang `menu.html` trên trình duyệt. | Hiển thị đầy đủ danh sách các món nước, hình ảnh/icon, mô tả và giá tiền chính xác. | Pass |
| **TC-02** | Tìm kiếm món nước | 1. Nhập từ khóa `"Trà sữa"` vào ô tìm kiếm.<br>2. Quan sát danh sách hiển thị. | Hệ thống lọc và chỉ hiển thị các món có chứa từ khóa `"Trà sữa"`. | Pass |
| **TC-03** | Lọc theo danh mục | 1. Bấm chọn nút danh mục `"Cà phê"`. | Danh sách chỉ hiển thị các món thuộc nhóm Cà phê, nút danh mục được tô sáng. | Pass |
| **TC-04** | Xem & chỉnh sửa giỏ hàng | 1. Mở trang `cart.html`.<br>2. Kiểm tra thông tin món, size, topping đã chọn.<br>3. Nhấn nút `+` hoặc `-` số lượng. | Hiển thị đúng tên món, size, topping. Số lượng thay đổi tương ứng khi bấm `+`/`-`. | Pass |
| **TC-05** | Tính tổng tiền đơn hàng | 1. Kiểm tra mục "Cộng giỏ hàng" tại trang `cart.html`. | Tổng cộng = Tạm tính + Phí giao hàng (hiển thị chính xác 60.000 đ với dữ liệu mẫu). | Pass |