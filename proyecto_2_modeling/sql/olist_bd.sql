DROP TABLE IF EXISTS Customers CASCADE;
DROP TABLE IF EXISTS Products CASCADE;
DROP TABLE IF EXISTS Orders CASCADE;
DROP TABLE IF EXISTS Sellers CASCADE;
DROP TABLE IF EXISTS Purchases CASCADE;
DROP TABLE IF EXISTS Payments CASCADE;
DROP TABLE IF EXISTS Reviews CASCADE;


CREATE TABLE Customers (
    customer_id VARCHAR(35) PRIMARY KEY,
    customer_unique_id VARCHAR(35) NOT NULL,
    customer_zip_code_prefix VARCHAR(5),
    customer_city VARCHAR(100),
    customer_state VARCHAR(2)
);

CREATE TABLE Products (
    product_id VARCHAR(35) PRIMARY KEY,
    product_category_name VARCHAR(50)
);

CREATE TABLE Orders (
    order_id VARCHAR(35) PRIMARY KEY,
    customer_id VARCHAR(35) NOT NULL REFERENCES Customers(customer_id),
    order_status VARCHAR(12) NOT NULL,
    order_purchase_timestamp TIMESTAMP NOT NULL,
    order_approved_at TIMESTAMP,
    order_delivered_carrier_date TIMESTAMP,
    order_delivered_customer_date TIMESTAMP,
    order_estimated_delivery_date TIMESTAMP
);

CREATE TABLE Sellers (
    seller_id VARCHAR(35) PRIMARY KEY,
    seller_zip_code_prefix VARCHAR(5),
    seller_city VARCHAR(100) NOT NULL,
    seller_state VARCHAR(5)
);

CREATE TABLE Purchases (
    purchase_id SERIAL PRIMARY KEY,
    order_id VARCHAR(35) NOT NULL REFERENCES Orders(order_id),
    product_id VARCHAR(35) NOT NULL REFERENCES Products(product_id),
    seller_id VARCHAR(35) NOT NULL REFERENCES Sellers(seller_id),
    price NUMERIC(12, 2),
    freight_value NUMERIC(12, 2)
);

CREATE TABLE Payments (
    payment_key SERIAL PRIMARY KEY,
    order_id VARCHAR(35) NOT NULL REFERENCES Orders(order_id),
    payment_type VARCHAR(15),
    payment_installments INT,
    payment_value NUMERIC(12, 2)
);

CREATE TABLE Reviews (
    review_key SERIAL PRIMARY KEY,
    review_id VARCHAR(35),
    order_id VARCHAR(35) NOT NULL REFERENCES Orders(order_id),
    review_score INT
);

CREATE INDEX idx_orders_customers ON Orders(customer_id);
CREATE INDEX idx_purchases_orders ON Purchases(order_id);
CREATE INDEX idx_purchases_products ON Purchases(product_id);
CREATE INDEX idx_purchases_sellers ON Purchases(seller_id);
CREATE INDEX idx_payments_orders ON Payments(order_id);
CREATE INDEX idx_reviews_orders ON Reviews(order_id);
CREATE INDEX idx_orders_status ON Orders(order_status);
CREATE INDEX idx_orders_purchases_tmstamp ON Orders(order_purchase_timestamp);