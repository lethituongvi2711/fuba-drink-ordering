-- Tạo cơ sở dữ liệu Fuba Drink Ordering (FUBA-30)
CREATE DATABASE FubaDrinkOrdering;
GO
USE FubaDrinkOrdering;
GO

-- 1. Bảng Danh mục đồ uống (Categories)
CREATE TABLE Categories (
    category_id INT IDENTITY(1,1) PRIMARY KEY,
    category_name NVARCHAR(100) NOT NULL,
    description NVARCHAR(255)
);

-- 2. Bảng Sản phẩm / Món nước (Drinks)
CREATE TABLE Drinks (
    drink_id INT IDENTITY(1,1) PRIMARY KEY,
    drink_name NVARCHAR(150) NOT NULL,
    category_id INT FOREIGN KEY REFERENCES Categories(category_id),
    base_price DECIMAL(10, 0) NOT NULL,
    image_url VARCHAR(255),
    is_available BIT DEFAULT 1
);

-- 3. Bảng Topping & Tùy chọn (Toppings)
CREATE TABLE Toppings (
    topping_id INT IDENTITY(1,1) PRIMARY KEY,
    topping_name NVARCHAR(100) NOT NULL,
    price DECIMAL(10, 0) NOT NULL
);

-- 4. Bảng Đơn hàng (Orders)
CREATE TABLE Orders (
    order_id INT IDENTITY(1,1) PRIMARY KEY,
    customer_name NVARCHAR(100) NOT NULL,
    phone_number VARCHAR(15) NOT NULL,
    total_amount DECIMAL(10, 0) NOT NULL,
    order_status NVARCHAR(50) DEFAULT N'Đang chờ xác nhận',
    created_at DATETIME DEFAULT GETDATE()
);

-- 5. Bảng Chi tiết đơn hàng (OrderDetails)
CREATE TABLE OrderDetails (
    detail_id INT IDENTITY(1,1) PRIMARY KEY,
    order_id INT FOREIGN KEY REFERENCES Orders(order_id),
    drink_id INT FOREIGN KEY REFERENCES Drinks(drink_id),
    size VARCHAR(10) DEFAULT 'M',
    sugar_level INT DEFAULT 100,
    ice_level INT DEFAULT 100,
    quantity INT NOT NULL,
    subtotal DECIMAL(10, 0) NOT NULL
);
GO

-- THÊM DỮ LIỆU MẪU (SEED DATA)
INSERT INTO Categories (category_name, description) VALUES
(N'Trà sữa', N'Các dòng trà sữa truyền thống và hiện đại'),
(N'Trà trái cây', N'Trà thanh mát kết hợp trái cây tươi'),
(N'Cà phê', N'Cà phê pha máy và pha phin đậm vị');

INSERT INTO Drinks (drink_name, category_id, base_price, image_url) VALUES
(N'Trà sữa trân châu đường đen', 1, 35000, 'images/ts-duong-den.jpg'),
(N'Trà sữa Matcha kem cheese', 1, 42000, 'images/ts-matcha.jpg'),
(N'Trà đào cam sả', 2, 32000, 'images/tra-dao.jpg'),
(N'Trà vải hoa hồng', 2, 34000, 'images/tra-vai.jpg'),
(N'Bạc xỉu đá', 3, 29000, 'images/bac-xiu.jpg');

INSERT INTO Toppings (topping_name, price) VALUES
(N'Trân châu đen', 5000),
(N'Trân châu trắng', 6000),
(N'Kem cheese', 10000),
(N'Thạch dừa', 5000);
GO
