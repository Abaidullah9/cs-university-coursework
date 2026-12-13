CREATE TABLE Products (
    id SERIAL PRIMARY KEY,
    product_name TEXT NOT NULL,    -- Name of the item
    ingredients TEXT,              -- List of ingredients
    image_url TEXT,                -- URL for the product image
    price DECIMAL,                 -- Price of the item
    rating DECIMAL,                -- Rating for the item
    category TEXT NOT NULL,        -- Type (Pizza, Burger, Drinks, Desserts)
    subcategory TEXT NOT NULL,     -- Subcategory (e.g., Pepperoni Pizza, Classic Beef Burger)
    discount DECIMAL,              -- Discount on the product
    restaurant_id INT REFERENCES Restaurant(restaurant_id) ON DELETE CASCADE -- Foreign key to Restaurant
);

DROP TABLE Account;
-- Deal Table
CREATE TABLE Deal (
    deal_id SERIAL PRIMARY KEY,
    deal_name TEXT NOT NULL,
    discount_percent DECIMAL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL
);

-- DealProducts Junction Table for Many-to-Many Relationship
CREATE TABLE DealProducts (
    deal_id INT REFERENCES Deal(deal_id) ON DELETE CASCADE,
    product_id INT REFERENCES Products(id) ON DELETE CASCADE,
    PRIMARY KEY (deal_id, product_id)
);

-- Restaurant Table
CREATE TABLE Restaurant (
    restaurant_id SERIAL PRIMARY KEY,
    restaurant_name TEXT NOT NULL,
    branch_city TEXT NOT NULL,
    contact_number TEXT NOT NULL,
    opening_time TIME NOT NULL,
    closing_time TIME NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Account (
    account_id SERIAL PRIMARY KEY,
    account_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    phone_number TEXT,
    type TEXT CHECK (type IN ('Admin', 'Manager')) NOT NULL,
    restaurant_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_restaurant FOREIGN KEY (restaurant_id) REFERENCES Restaurant(restaurant_id) ON DELETE CASCADE,
    CONSTRAINT chk_restaurant_id CHECK (
        (type = 'Admin' AND restaurant_id IS NULL) OR
        (type = 'Manager' AND restaurant_id IS NOT NULL)
    )
);
drop TABLE Account;

INSERT INTO Products (product_name, ingredients, image_url, price, rating, category, subcategory, discount, restaurant_id)
VALUES 
('Pepperoni Pizza', 'Pepperoni, mozzarella, tomato sauce', 'image_url_1', 9.99, 4.5, 'Pizza', 'Pepperoni Pizza', NULL, 1),
('Cheese Burger', 'Beef patty, lettuce, tomato, cheese', 'image_url_2', 7.99, 4.7, 'Burger', 'Classic Beef Burger', NULL, 1),
('Mango Smoothie', 'Mango, yogurt, honey', 'image_url_3', 4.99, 4.8, 'Drinks', 'Smoothie', NULL, 1),
('Chocolate Cake', 'Rich chocolate cake with frosting', 'image_url_4', 5.99, 4.6, 'Desserts', 'Cake', NULL, 1),
('Tikka Masala Pizza', 'Chicken tikka, mozzarella, spicy sauce', 'image_url_5', 11.99, 4.8, 'Pizza', 'Tikka Masala Pizza', NULL, 1);

-- Products for another restaurant
INSERT INTO Products (product_name, ingredients, image_url, price, rating, category, subcategory, discount, restaurant_id)
VALUES 
('BBQ Chicken Pizza', 'BBQ chicken, mozzarella, onions', 'image_url_6', 10.99, 4.4, 'Pizza', 'BBQ Chicken Pizza', NULL, 2),
('Veggie Burger', 'Grilled veggie patty, lettuce, tomato', 'image_url_7', 6.99, 4.5, 'Burger', 'Veggie Burger', NULL, 2),
('Strawberry Milkshake', 'Strawberries, ice cream, milk', 'image_url_8', 3.99, 4.9, 'Drinks', 'Milkshake', NULL, 2),
('Fruit Tart', 'Pastry crust filled with custard and fruits', 'image_url_9', 4.99, 4.3, 'Desserts', 'Tart', NULL, 2);
INSERT INTO Deal (deal_name, discount_percent, start_date, end_date)
VALUES
    ('Buy 1 Get 1 Free Pizza', 50, '2024-09-01', '2024-09-30'),
    ('20% off on All Desserts', 20, '2024-09-10', '2024-10-10'),
    ('Free Drink with Every Burger', 100, '2024-09-05', '2024-09-20');

-- For the "Buy 1 Get 1 Free Pizza" deal (deal_id = 1), link it to the pizzas
INSERT INTO DealProducts (deal_id, product_id)
VALUES
    (1, 1),  -- Pepperoni Pizza
    (1, 2);  -- Tikka Masala Pizza

-- For the "20% off on All Desserts" deal (deal_id = 2), link it to the dessert
INSERT INTO DealProducts (deal_id, product_id)
VALUES
    (2, 5);  -- Chocolate Cake

-- For the "Free Drink with Every Burger" deal (deal_id = 3), link it to the burger and drink
INSERT INTO DealProducts (deal_id, product_id)
VALUES
    (3, 3),  -- Classic Beef Burger
    (3, 4);  -- Coke


-- Insert sample data into the Restaurant table
INSERT INTO Restaurant (restaurant_name, branch_city, contact_number, opening_time, closing_time)
VALUES 
('Fast Food Hub - City Center', 'Karachi', '021-1234567', '10:00:00', '22:00:00'),
('Fast Food Hub - Gulshan', 'Karachi', '021-7654321', '09:00:00', '23:00:00'),
('Fast Food Hub - Clifton', 'Karachi', '021-9876543', '11:00:00', '21:00:00'),
('Fast Food Hub - Lahore', 'Lahore', '042-1234567', '10:30:00', '22:30:00'),
('Fast Food Hub - Islamabad', 'Islamabad', '051-7654321', '09:30:00', '23:30:00');

INSERT INTO Account (account_name, email, password, phone_number, type, restaurant_id)
VALUES 
('John Doe', 'john@example.com', 'admin123', '021-1111111', 'Admin', NULL), -- Admin without a restaurant
('Alice Smith', 'alice@example.com', 'manager123', '021-2222222', 'Manager', 1), -- Manager for Fast Food Hub - City Center
('Bob Johnson', 'bob@example.com', 'manager123', '021-3333333', 'Manager', 2), -- Manager for Fast Food Hub - Gulshan
('Charlie Brown', 'charlie@example.com', 'manager123', '021-4444444', 'Manager', 3), -- Manager for Fast Food Hub - Clifton
('David Wilson', 'david@example.com', 'manager123', '042-5555555', 'Manager', 4), -- Manager for Fast Food Hub - Lahore
('Eve Davis', 'eve@example.com', 'manager123', '051-6666666', 'Manager', 5); -- Manager for Fast Food Hub - Islamabad

SELECT 
    a.account_id,
    a.account_name,
    a.email,
    a.phone_number,
    a.type,
    r.restaurant_id,
    r.restaurant_name,
    r.branch_city,
    r.contact_number,
    p.id AS product_id,
    p.product_name,
    p.category,
    p.subcategory,
    d.deal_id,
    d.deal_name,
    d.discount_percent
FROM 
    Account a
LEFT JOIN 
    Restaurant r ON a.restaurant_id = r.restaurant_id
LEFT JOIN 
    Products p ON r.restaurant_id = p.restaurant_id  -- Assuming a foreign key relationship here
LEFT JOIN 
    DealProducts dp ON p.id = dp.product_id
LEFT JOIN 
    Deal d ON dp.deal_id = d.deal_id
ORDER BY 
    a.account_id, r.restaurant_id, p.id;