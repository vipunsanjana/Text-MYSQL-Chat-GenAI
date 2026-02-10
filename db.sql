-- =========================
-- CREATE DATABASE
-- =========================
DROP DATABASE IF EXISTS ecommerce_db;
CREATE DATABASE ecommerce_db;
USE ecommerce_db;

-- =========================
-- 1. CUSTOMER
-- =========================
CREATE TABLE Customer (
    CustomerId INT AUTO_INCREMENT,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Email VARCHAR(100) NOT NULL,
    Phone VARCHAR(20),
    Address VARCHAR(200),
    City VARCHAR(50),
    Country VARCHAR(50),
    PRIMARY KEY (CustomerId)
);

INSERT INTO Customer (FirstName, LastName, Email, Phone, Address, City, Country) VALUES
('John', 'Doe', 'john.doe@example.com', '1234567890', '123 Elm St', 'New York', 'USA'),
('Jane', 'Smith', 'jane.smith@example.com', '2345678901', '456 Oak St', 'Los Angeles', 'USA'),
('Alice', 'Johnson', 'alice.johnson@example.com', '3456789012', '789 Pine St', 'Chicago', 'USA');

-- =========================
-- 2. CATEGORY
-- =========================
CREATE TABLE Category (
    CategoryId INT AUTO_INCREMENT,
    CategoryName VARCHAR(100) NOT NULL,
    Description VARCHAR(255),
    PRIMARY KEY (CategoryId)
);

INSERT INTO Category (CategoryName, Description) VALUES
('Electronics', 'Electronic gadgets and devices'),
('Books', 'Various genres of books'),
('Clothing', 'Apparel and clothing items');

-- =========================
-- 3. SUPPLIER
-- =========================
CREATE TABLE Supplier (
    SupplierId INT AUTO_INCREMENT,
    SupplierName VARCHAR(100) NOT NULL,
    ContactEmail VARCHAR(100),
    Phone VARCHAR(20),
    PRIMARY KEY (SupplierId)
);

INSERT INTO Supplier (SupplierName, ContactEmail, Phone) VALUES
('Tech Supplies Co.', 'contact@techsupplies.com', '1112223333'),
('Book World', 'info@bookworld.com', '2223334444'),
('Fashion Hub', 'support@fashionhub.com', '3334445555');

-- =========================
-- 4. PRODUCT
-- =========================
CREATE TABLE Product (
    ProductId INT AUTO_INCREMENT,
    ProductName VARCHAR(150) NOT NULL,
    CategoryId INT NOT NULL,
    SupplierId INT,
    UnitPrice DECIMAL(10,2) NOT NULL,
    StockQuantity INT NOT NULL,
    PRIMARY KEY (ProductId),
    FOREIGN KEY (CategoryId) REFERENCES Category(CategoryId),
    FOREIGN KEY (SupplierId) REFERENCES Supplier(SupplierId)
);

INSERT INTO Product (ProductName, CategoryId, SupplierId, UnitPrice, StockQuantity) VALUES
('Smartphone X', 1, 1, 699.99, 50),
('Laptop Pro', 1, 1, 1299.99, 30),
('Mystery Novel', 2, 2, 19.99, 100),
('T-Shirt', 3, 3, 14.99, 200);

-- =========================
-- 5. EMPLOYEE
-- =========================
CREATE TABLE Employee (
    EmployeeId INT AUTO_INCREMENT,
    FirstName VARCHAR(50),
    LastName VARCHAR(50),
    Email VARCHAR(100),
    Phone VARCHAR(20),
    PRIMARY KEY (EmployeeId)
);

INSERT INTO Employee (FirstName, LastName, Email, Phone) VALUES
('Michael', 'Scott', 'michael.scott@dundermifflin.com', '5551112222'),
('Pam', 'Beesly', 'pam.beesly@dundermifflin.com', '5553334444');

-- =========================
-- 6. SHIPPER
-- =========================
CREATE TABLE Shipper (
    ShipperId INT AUTO_INCREMENT,
    ShipperName VARCHAR(100),
    Phone VARCHAR(20),
    PRIMARY KEY (ShipperId)
);

INSERT INTO Shipper (ShipperName, Phone) VALUES
('Fast Express', '6661112222'),
('Quick Ship', '6663334444');

-- =========================
-- 7. ORDERS
-- =========================
CREATE TABLE Orders (
    OrderId INT AUTO_INCREMENT,
    CustomerId INT NOT NULL,
    EmployeeId INT,
    ShipperId INT,
    OrderDate DATETIME NOT NULL,
    Status VARCHAR(50),
    TotalAmount DECIMAL(10,2),
    PRIMARY KEY (OrderId),
    FOREIGN KEY (CustomerId) REFERENCES Customer(CustomerId),
    FOREIGN KEY (EmployeeId) REFERENCES Employee(EmployeeId),
    FOREIGN KEY (ShipperId) REFERENCES Shipper(ShipperId)
);

INSERT INTO Orders (CustomerId, EmployeeId, ShipperId, OrderDate, Status, TotalAmount) VALUES
(1, 1, 1, '2026-02-10 10:00:00', 'Pending', 699.99),
(2, 2, 2, '2026-02-09 12:30:00', 'Shipped', 1319.98);

-- =========================
-- 8. ORDER ITEM
-- =========================
CREATE TABLE OrderItem (
    OrderItemId INT AUTO_INCREMENT,
    OrderId INT NOT NULL,
    ProductId INT NOT NULL,
    Quantity INT NOT NULL,
    UnitPrice DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (OrderItemId),
    FOREIGN KEY (OrderId) REFERENCES Orders(OrderId),
    FOREIGN KEY (ProductId) REFERENCES Product(ProductId)
);

INSERT INTO OrderItem (OrderId, ProductId, Quantity, UnitPrice) VALUES
(1, 1, 1, 699.99),
(2, 2, 1, 1299.99),
(2, 4, 1, 14.99);

-- =========================
-- 9. PAYMENT
-- =========================
CREATE TABLE Payment (
    PaymentId INT AUTO_INCREMENT,
    OrderId INT NOT NULL,
    PaymentDate DATETIME NOT NULL,
    PaymentMethod VARCHAR(50),
    Amount DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (PaymentId),
    FOREIGN KEY (OrderId) REFERENCES Orders(OrderId)
);

INSERT INTO Payment (OrderId, PaymentDate, PaymentMethod, Amount) VALUES
(1, '2026-02-10 10:05:00', 'Credit Card', 699.99),
(2, '2026-02-09 12:35:00', 'PayPal', 1314.98);

-- =========================
-- 10. REVIEW
-- =========================
CREATE TABLE Review (
    ReviewId INT AUTO_INCREMENT,
    ProductId INT NOT NULL,
    CustomerId INT NOT NULL,
    Rating INT,
    Comment VARCHAR(500),
    PRIMARY KEY (ReviewId),
    FOREIGN KEY (ProductId) REFERENCES Product(ProductId),
    FOREIGN KEY (CustomerId) REFERENCES Customer(CustomerId)
);

INSERT INTO Review (ProductId, CustomerId, Rating, Comment) VALUES
(1, 1, 5, 'Excellent smartphone, very fast!'),
(3, 2, 4, 'Interesting book, good read');

-- =========================
-- 11. WISHLIST
-- =========================
CREATE TABLE Wishlist (
    WishlistId INT AUTO_INCREMENT,
    CustomerId INT NOT NULL,
    ProductId INT NOT NULL,
    PRIMARY KEY (WishlistId),
    FOREIGN KEY (CustomerId) REFERENCES Customer(CustomerId),
    FOREIGN KEY (ProductId) REFERENCES Product(ProductId)
);

INSERT INTO Wishlist (CustomerId, ProductId) VALUES
(1, 2),
(2, 1),
(3, 3);
