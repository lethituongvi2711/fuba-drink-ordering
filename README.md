# Fuba Drink Ordering

## Giới thiệu

- Nhóm: 06
- Đề tài: Hệ thống đặt đồ uống trực tuyến và quản lý quầy Fuba Drink Ordering
- Mô tả: Ứng dụng web đặt đồ uống cho quán Fuba hỗ trợ xem thực đơn, tìm kiếm/lọc món, tùy chỉnh size/đá/đường và topping, quản lý giỏ hàng, áp dụng mã khuyến mãi, thanh toán và theo dõi trạng thái đơn theo thời gian thực. Hệ thống cung cấp giao diện riêng cho khách hàng, nhân viên quầy xử lý/in phiếu pha chế khổ 58mm/80mm và quản trị viên quản lý CRUD thực đơn, tồn kho, báo cáo doanh thu cùng phân quyền. Quy trình phát triển tuân thủ Git workflow qua Pull Request và theo dõi tiến độ trên Jira.
- Công nghệ: HTML, CSS, JavaScript, Python (FastAPI / Flask), SQLite, Git/GitHub, Jira
- Link Jira: https://tuonvy-1794310263444.atlassian.net/jira/software/projects/FUBA/boards/3/backlog

## Cài đặt và chạy

1. Yêu cầu: Python 3.x, SQLite, trình duyệt hiện đại (Chrome/Edge), Git (tùy chọn).
2. Cài thư viện: `pip install -r requirements.txt`
3. Tạo cơ sở dữ liệu: Khởi tạo/nạp dữ liệu mẫu từ `database/seed_data.sql` (hoặc tự động tạo SQLite khi chạy API tùy cấu hình backend).
4. Chạy chương trình: Khởi chạy backend (cổng `5000`, `5001`) và phục vụ thư mục `frontend/` qua HTTP server (cổng `5500`, có thể dùng `run_fuba.bat` ở local nếu đã cấu hình).
5. Tài khoản dùng thử: Không yêu cầu đăng nhập ở bản demo (hoặc điền nếu có tài khoản riêng).

## Thành viên

| Mã SV | Họ và tên | GitHub | Email commit | Vai trò |
|---|---|---|---|---|
| 25S1080053 | Lê Thị Tường Vi | lethituongvi2711 | lethituongvy2701.qt@gmail.com | Nhóm trưởng |
| 25S1080027 | Phan Thị Yến Nhi | phanthiyennhi896-stack | phanthiyennhi896@gmail.com | Thành viên |
| 25S1080045 | Trương Thị Ngọc Diệp | TruongDiep7 | truongdiep7@gmail.com | Thành viên |
| 25S1080042 | Đoàn Lý Tường Vy | sunkypoll36-rgb | sunkypoll36@gmail.com | Thành viên  |
| 25S1080047 | Lê Phạm Thanh Huyền | thanhhuyen3003200722-commits | thanhhuyen3003200722@gmail.com | Thành viên  |

## Phân công và đóng góp

| Mã SV | Họ và tên | Nhiệm vụ chính | PR tiêu biểu | Đóng góp (%) |
|---|---|---|---|---|
| 25S1080053 | Lê Thị Tường Vi | Quản lý Jira/backlog (FUBA-1, FUBA-6, FUBA-13, FUBA-14, FUBA-15, FUBA-16, FUBA-21, FUBA-24, FUBA-28); tích hợp API thực đơn & giỏ hàng; CRUD thực đơn; lưu đơn SQLite & voucher; đổi cổng API 5001; thiết kế lại trang chủ, ảnh món (Matcha Cookie Đá Xay), nền ấm toàn site & polish `home.css` | #3, #7, #12, #16, #25, #26, #27, #30, #31, #32, #33 | 100 |
| 25S1080027 | Nhi Phan Thị Yến | Thiết kế ERD 6 bảng & script DB (FUBA-4, FUBA-22); xây dựng API `/drinks` & `POST /orders` (FUBA-29, FUBA-35, FUBA-36); đồng bộ assets/API và ảnh thực đơn trang chủ | #28, #29 | 100 |
| 25S1080045 | Trương Thị Ngọc Diệp | Tùy chỉnh ly & giỏ hàng (FUBA-8); khởi tạo repo & nhánh (FUBA-2); tìm kiếm/lọc món (FUBA-7); bộ test case & đặc tả API (FUBA-27, FUBA-32); giao diện xử lý đơn tại quầy (FUBA-11) | #4, #8, #15, #18, #19 | 100 |
| 25S1080042 | Đoàn Lý Tường Vy | Khung FastAPI & healthcheck (FUBA-5); API đặt/theo dõi đơn (FUBA-9); API danh mục & đồ uống (FUBA-23); CSDL & `seed_data.sql` (FUBA-30); giao diện in phiếu 58mm/80mm (FUBA-12) | #6, #10, #11, #13, #23 | 100 |
| 25S1080047 | Lê Phạm Thanh Huyền | Kiến trúc 3-Tier (FUBA-3); đặc tả API & topping (FUBA-25); giao diện checkout, theo dõi đơn, lịch sử đơn & điều hướng (FUBA-31, FUBA-10) | #5, #9, #14, #17, #20, #21, #22, #24 | 100 |

Ghi chú: Một số tiêu đề ticket Jira bị rút gọn ở cuối dòng trên ảnh chụp màn hình nên được giữ nguyên phần hiển thị thực tế; email commit và tỷ lệ đóng góp (%) cần nhóm xác nhận thống nhất qua PR trước khi nộp.

## Nhật ký chi tiết (Jira & GitHub)

### Lê Thị Tường Vi (`lethituongvi2711`)
- Jira (9/9): FUBA-1, FUBA-6, FUBA-13, FUBA-14, FUBA-15, FUBA-16, FUBA-21, FUBA-24, FUBA-28.
- GitHub (`main`): PR #33 (`992c28d` <- `59ea817`), PR #32 (`b665bae` <- `55746e5`), PR #31 (`e307072` <- `80bc223`), PR #30 (`811fe00`, gồm `b06ebd3`, `cbf4679`, `5330b59`), PR #27 (`099eaf3` <- `56af198`), PR #26 (`a46ac3b` <- `7431dda`), PR #25 (`5af40c8` <- `fc2d26e`), PR #16 (`3adbd93` <- `093c690`), PR #12 (`9dbba9a` <- `1835943`), PR #7 (`6f834ee` <- `3d6c4df`), PR #3 (`8b7a6f9` <- `88deacc`), PR #2 (`68fe350`).
- Cập nhật gần nhất: Áp nền Ấm cam-kem (`#fuba-vibrant-bg`) cho 8 trang HTML trong `frontend/`, hoàn thiện `assets/home.css` qua PR #33 và dọn nhánh sau merge.

### Nhi Phan Thị Yến (`phanthiyennhi896-stack`)
- Jira (5/5): FUBA-4, FUBA-22, FUBA-29, FUBA-35, FUBA-36.
- GitHub (`main`): PR #29 (`e539809`, `fix/assets-api-sync`), PR #28 (`822902b`, `feat/homepage-menu-images`).

### Diệp Trương (`TruongDiep7`)
- Jira (6/6 - Done): FUBA-8, FUBA-2, FUBA-7, FUBA-27, FUBA-11, FUBA-32.
- GitHub: PR #19 (merge `109314c`, commit `633e464`), PR #18 (`31eb394`), PR #15 (`28884cf`), PR #8 (`6e2f846`), PR #4 (`4050944`).

### Đoàn Lý Tường Vy (`sunkypoll36-rgb`)
- Jira: FUBA-5, FUBA-9, FUBA-23, FUBA-30, FUBA-12.
- GitHub: PR #6, #10, #11, #13, #23 (FastAPI/API, dọn `.env.txt`, `database/seed_data.sql`, `frontend/print-slip.html`, `frontend/counter-orders.html`).

### Lê Phạm Thanh Huyền (`thanhhuyen3003200722-commits`)
- Jira: FUBA-3, FUBA-25, FUBA-31, FUBA-10.
- GitHub: PR #5 (`5a28e84`, `f3d10b4`, `01bcd3e`), PR #9 (`3b7efb1`, `a0b12d7`), PR #14 (`c46869a`, `8cbebfd`), PR #17 (`77c3e52`, `5f690a5`), PR #20 (`cf2f66d`, `c3b0bc9`), PR #21 (`df8c8fb`, `9050f94`), PR #22 (`c4d3ba0`, `8b3ed7f`), PR #24 (`2879d36`, `fce2b2f`).
