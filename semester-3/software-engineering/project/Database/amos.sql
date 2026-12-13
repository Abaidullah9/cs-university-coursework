DROP TABLE IF EXISTS Feedback;
DROP TABLE IF EXISTS IsOutOfStock;
DROP TABLE IF EXISTS Payment;
DROP TABLE IF EXISTS OrderStatus;
DROP TABLE IF EXISTS PlacedOrder;
DROP TABLE IF EXISTS SittingTable;
DROP TABLE IF EXISTS Account;
DROP TABLE IF EXISTS Branch;
DROP TABLE IF EXISTS DealProduct;
DROP TABLE IF EXISTS Deal;
DROP TABLE IF EXISTS ProductRating;
DROP TABLE IF EXISTS Product;

-- Table to store product details
CREATE TABLE IF NOT EXISTS Product (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    image_url TEXT,
    price DECIMAL(10, 2),
    estimated_time INT,
    category TEXT NOT NULL,
    subcategory TEXT,
    discount_percent DECIMAL(5, 2) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);
-- Table to store product ratings
CREATE TABLE IF NOT EXISTS ProductRating (
    id SERIAL PRIMARY KEY,
    product_id INT REFERENCES Product(id) ON DELETE CASCADE,
    rating DECIMAL(3, 2) NOT NULL DEFAULT 5 CHECK (rating >= 0 AND rating <= 5),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
-- Table to store deals (e.g., discounts or offers)
CREATE TABLE IF NOT EXISTS Deal (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    image_url TEXT,
    price DECIMAL(10, 2)
);
-- Junction table to manage many-to-many relationships between Deals and Product
CREATE TABLE IF NOT EXISTS DealProduct (
    deal_id INT REFERENCES Deal(id) ON DELETE CASCADE,
    product_id INT REFERENCES Product(id) ON DELETE CASCADE,
    PRIMARY KEY (deal_id, product_id)
);
-- Table to store branch information
CREATE TABLE IF NOT EXISTS Branch (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL
);
-- Table to manage user accounts (Admin or Manager)
CREATE TABLE IF NOT EXISTS Account (
    id SERIAL PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    branch_id INT REFERENCES Branch(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    acc_type TEXT CHECK (acc_type IN ('admin', 'manager')) NOT NULL,
    -- Manager's branch (only managers are associated with a branch)
    CHECK (
        (
            acc_type = 'admin'
            AND branch_id IS NULL
        )
        OR (
            acc_type = 'manager'
            AND branch_id IS NOT NULL
        )
    )
);
-- Table to store branch-specific table for seating
CREATE TABLE IF NOT EXISTS SittingTable (
    id SERIAL PRIMARY KEY,
    branch_id INT REFERENCES Branch(id) ON DELETE CASCADE
);
-- Table to manage order placed by customers
CREATE TABLE IF NOT EXISTS PlacedOrder (
    id SERIAL PRIMARY KEY,
    product_id INT REFERENCES Product(id) ON DELETE CASCADE,
    deal_id INT REFERENCES Deal(id) ON DELETE CASCADE,
    table_id INT REFERENCES SittingTable(id) ON DELETE CASCADE,
    branch_id INT REFERENCES Branch(id) ON DELETE CASCADE,
    quantity INT NOT NULL DEFAULT 1,
    is_deal BOOLEAN NOT NULL DEFAULT FALSE,
    total_price DECIMAL(10, 2) NOT NULL,
    order_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    estimated_time int,
    description TEXT,
    -- Check constraint to ensure either product or deal is selected, not both
    CHECK (
        (
            product_id IS NOT NULL
            AND deal_id IS NULL
            AND is_deal = FALSE
        )
        OR (
            product_id IS NULL
            AND deal_id IS NOT NULL
            AND is_deal = TRUE
        )
    )
);
-- Table to store order status (e.g., pending, in progress, completed)
CREATE TABLE IF NOT EXISTS OrderStatus (
    id SERIAL PRIMARY KEY,
    order_id INT REFERENCES PlacedOrder(id) ON DELETE CASCADE,
    status TEXT CHECK (status IN ('pending', 'in_progress', 'completed')) NOT NULL DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
-- Table to pay for order
CREATE TABLE IF NOT EXISTS Payment (
    id SERIAL PRIMARY KEY,
    order_id INT REFERENCES PlacedOrder(id) ON DELETE CASCADE,
    amount DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
-- Table to store product availability in branches
CREATE TABLE IF NOT EXISTS IsOutOfStock (
    product_id INT REFERENCES Product(id) ON DELETE CASCADE,
    branch_id INT REFERENCES Branch(id) ON DELETE CASCADE,
    PRIMARY KEY (product_id, branch_id)
);
-- Table to store customer feedback and ratings
CREATE TABLE IF NOT EXISTS Feedback (
    id SERIAL PRIMARY KEY,
    order_id INT REFERENCES PlacedOrder(id) ON DELETE CASCADE,
    rating DECIMAL(3, 2) NOT NULL DEFAULT 5 CHECK (rating >= 0 AND rating <= 5),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- get product details according to the specified category and subcategory with its rating and how many people have rated it and also check to see if it is in stock
SELECT
    p.id,
    p.name,
    p.description,
    p.image_url,
    p.price,
    p.category,
    p.subcategory,
    p.discount_percent,
    AVG(pr.rating) AS avg_rating,
    COUNT(pr.rating) AS total_ratings,
    CASE
        WHEN i.branch_id IS NULL THEN FALSE
        ELSE TRUE
    END AS is_in_stock
FROM
    Product p
LEFT JOIN ProductRating pr ON p.id = pr.product_id
LEFT JOIN IsOutOfStock i ON p.id = i.product_id
WHERE
    p.category = 'Food'
    AND p.subcategory = 'Pizza'
GROUP BY
    p.id,
    p.name,
    p.description,
    p.image_url,
    p.price,
    p.category,
    p.subcategory,
    p.discount_percent,
    i.branch_id;

-- get single product details with its rating and how many people have rated it and also check to see if it is in stock
SELECT
    p.id,
    p.name,
    p.description,
    p.image_url,
    p.price,
    p.category,
    p.subcategory,
    p.discount_percent,
    AVG(pr.rating) AS avg_rating,
    COUNT(pr.rating) AS total_ratings,
    CASE
        WHEN i.branch_id IS NULL THEN FALSE
        ELSE TRUE
    END AS is_in_stock
FROM
    Product p
LEFT JOIN ProductRating pr ON p.id = pr.product_id
LEFT JOIN IsOutOfStock i ON p.id = i.product_id
WHERE
    p.id = 1
GROUP BY
    p.id,
    p.name,
    p.description,
    p.image_url,
    p.price,
    p.category,
    p.subcategory,
    p.discount_percent,
    i.branch_id;
    

-- get all deals grouped by their product
SELECT 
    d.id,
    d.name,
    d.description,
    d.image_url,
    d.price
FROM
    Deal d
JOIN DealProduct dp ON d.id = dp.deal_id
JOIN Product p ON dp.product_id = p.id
GROUP BY
    d.id,
    d.name,
    d.description,
    d.image_url,
    d.price;

-- get single deal details with its products
SELECT 
    d.id,
    d.name,
    d.description,
    d.image_url,
    d.price,
    p.id AS product_id,
    p.name AS product_name,
    p.description AS product_description,
    p.image_url AS product_image_url,
    p.category AS product_category,
    p.subcategory AS product_subcategory
FROM
    Deal d
JOIN DealProduct dp ON d.id = dp.deal_id
JOIN Product p ON dp.product_id = p.id
WHERE
    d.id = 1;
-- get all order with their status of a specific branch with product details of which the payment info is not found
SELECT
    po.id AS order_id,
    po.order_date,
    po.table_id,
    p.id AS product_id,
    p.name AS product_name,
    po.quantity,
    po.description,
    po.total_price,
    os.status
FROM
    PlacedOrder po
JOIN OrderStatus os ON po.id = os.order_id
JOIN Product p ON po.product_id = p.id
WHERE
    po.branch_id = 1
    AND NOT EXISTS (
        SELECT
            1
        FROM
            Payment py
        WHERE
            py.order_id = po.id
    );

    -- Insert data into Product table with categories and subcategories
INSERT INTO Product (name, description, image_url, price, estimated_time, category, subcategory, discount_percent)
VALUES
    -- Pizza Category
    ('Pepperoni Pizza', 'Pizza topped with pepperoni slices', 'https://example.com/pepperoni.jpg', 12.99, INTERVAL '30 minutes', 'Pizza', 'Pepperoni', 10.00),
    ('Margherita Pizza', 'Classic pizza with mozzarella and basil', 'https://example.com/margherita.jpg', 10.99, INTERVAL '25 minutes', 'Pizza', 'Margherita', 5.00),
    ('BBQ Chicken Pizza', 'Pizza topped with BBQ chicken', 'https://example.com/bbq_chicken.jpg', 13.99, INTERVAL '35 minutes', 'Pizza', 'BBQ Chicken', 8.00),
    ('Veggie Pizza', 'Pizza with bell peppers, onions, and mushrooms', 'https://example.com/veggie_pizza.jpg', 11.99, INTERVAL '20 minutes', 'Pizza', 'Veggie', 0.00),
    ('Hawaiian Pizza', 'Pizza topped with ham and pineapple', 'https://example.com/hawaiian.jpg', 14.50, INTERVAL '30 minutes', 'Pizza', 'Hawaiian', 7.50),

    -- Burgers Category
    ('Beef Burger', 'Juicy beef burger with cheese and onions', 'https://example.com/beef_burger.jpg', 9.99, INTERVAL '15 minutes', 'Burgers', 'Beef', 0.00),
    ('Chicken Burger', 'Grilled chicken burger with lettuce and mayo', 'https://example.com/chicken_burger.jpg', 8.99, INTERVAL '15 minutes', 'Burgers', 'Chicken', 5.00),
    ('Veggie Burger', 'Vegetarian burger with plant-based patty', 'https://example.com/veggie_burger.jpg', 7.99, INTERVAL '12 minutes', 'Burgers', 'Veggie', 0.00),
    ('Cheese Burger', 'Classic cheeseburger with melted cheddar', 'https://example.com/cheese_burger.jpg', 9.50, INTERVAL '10 minutes', 'Burgers', 'Cheese', 3.00),
    ('Double Beef Burger', 'Double patty beef burger', 'https://example.com/double_beef_burger.jpg', 12.50, INTERVAL '20 minutes', 'Burgers', 'Double Beef', 7.50),

    -- Drinks Category
    ('Coca-Cola', 'Chilled can of Coca-Cola', 'https://example.com/coke.jpg', 1.99, INTERVAL '5 minutes', 'Drinks', 'Soda', 0.00),
    ('Pepsi', 'Chilled can of Pepsi', 'https://example.com/pepsi.jpg', 1.99, INTERVAL '5 minutes', 'Drinks', 'Soda', 0.00),
    ('Lemonade', 'Refreshing homemade lemonade', 'https://example.com/lemonade.jpg', 2.50, INTERVAL '7 minutes', 'Drinks', 'Juice', 0.00),
    ('Iced Tea', 'Iced tea with lemon', 'https://example.com/iced_tea.jpg', 2.99, INTERVAL '7 minutes', 'Drinks', 'Iced Tea', 0.00),
    ('Orange Juice', 'Freshly squeezed orange juice', 'https://example.com/orange_juice.jpg', 3.50, INTERVAL '6 minutes', 'Drinks', 'Juice', 0.00),

    -- Desserts Category
    ('Chocolate Cake', 'Rich chocolate cake with frosting', 'https://example.com/chocolate_cake.jpg', 5.99, INTERVAL '10 minutes', 'Desserts', 'Cake', 0.00),
    ('Apple Pie', 'Warm apple pie with cinnamon', 'https://example.com/apple_pie.jpg', 4.99, INTERVAL '12 minutes', 'Desserts', 'Pie', 5.00),
    ('Ice Cream Sundae', 'Vanilla ice cream with chocolate syrup', 'https://example.com/sundae.jpg', 3.99, INTERVAL '5 minutes', 'Desserts', 'Ice Cream', 0.00),
    ('Cheesecake', 'Creamy cheesecake with strawberry topping', 'https://example.com/cheesecake.jpg', 6.50, INTERVAL '8 minutes', 'Desserts', 'Cheesecake', 0.00),
    ('Brownies', 'Chocolate fudge brownies', 'https://example.com/brownies.jpg', 3.99, INTERVAL '8 minutes', 'Desserts', 'Brownies', 0.00),

    -- Special Category
    ('Family Feast', 'Family meal deal with 2 pizzas, wings, and drinks', 'https://example.com/family_feast.jpg', 29.99, INTERVAL '45 minutes', 'Special', 'Family Feast', 10.00),
    ('Combo Deal', 'Burger, fries, and drink combo', 'https://example.com/combo_deal.jpg', 12.99, INTERVAL '20 minutes', 'Special', 'Combo', 8.00),
    ('Party Pack', 'Party pack with pizzas and drinks for 6 people', 'https://example.com/party_pack.jpg', 49.99, INTERVAL '60 minutes', 'Special', 'Party Pack', 15.00),
    ('Holiday Special', 'Holiday meal special with dessert', 'https://example.com/holiday_special.jpg', 19.99, INTERVAL '40 minutes', 'Special', 'Holiday Special', 5.00),
    ('Kids Meal', 'Kids meal with mini burger, fries, and juice', 'https://example.com/kids_meal.jpg', 6.99, INTERVAL '15 minutes', 'Special', 'Kids Meal', 0.00),

    -- Toppings on Pizza Category
    ('Extra Cheese', 'Add extra cheese to any pizza', 'https://example.com/extra_cheese.jpg', 1.99, INTERVAL '2 minutes', 'Toppings on Pizza', 'Cheese', 0.00),
    ('Mushrooms', 'Add mushrooms as topping', 'https://example.com/mushrooms.jpg', 1.50, INTERVAL '2 minutes', 'Toppings on Pizza', 'Mushrooms', 0.00),
    ('Olives', 'Add olives as topping', 'https://example.com/olives.jpg', 1.50, INTERVAL '2 minutes', 'Toppings on Pizza', 'Olives', 0.00),
    ('Jalapenos', 'Add spicy jalapenos as topping', 'https://example.com/jalapenos.jpg', 1.50, INTERVAL '2 minutes', 'Toppings on Pizza', 'Jalapenos', 0.00),
    ('Chicken Tikka', 'Add chicken tikka as topping', 'https://example.com/chicken_tikka.jpg', 2.99, INTERVAL '5 minutes', 'Toppings on Pizza', 'Chicken Tikka', 0.00),

    -- Chicken Foods Category
    ('Buffalo Wings', 'Spicy buffalo wings', 'https://example.com/buffalo_wings.jpg', 6.99, INTERVAL '15 minutes', 'Chicken Foods', 'Wings', 10.00),
    ('Chicken Nuggets', 'Crispy chicken nuggets', 'https://example.com/nuggets.jpg', 4.99, INTERVAL '10 minutes', 'Chicken Foods', 'Nuggets', 0.00),
    ('Grilled Chicken', 'Grilled chicken breast with herbs', 'https://example.com/grilled_chicken.jpg', 9.99, INTERVAL '20 minutes', 'Chicken Foods', 'Grilled Chicken', 7.50),
    ('Fried Chicken', 'Crispy fried chicken', 'https://example.com/fried_chicken.jpg', 7.99, INTERVAL '15 minutes', 'Chicken Foods', 'Fried Chicken', 5.00),
    ('Chicken Tenders', 'Crispy chicken tenders', 'https://example.com/chicken_tenders.jpg', 6.50, INTERVAL '12 minutes', 'Chicken Foods', 'Tenders', 0.00);

SELECT *FROM Product;
Drop TABLE Product;

TRUNCATE TABLE Deal;

INSERT INTO Deal (name, description, image_url, price)
VALUES
    ('Family Feast Deal', 'Family meal with 2 pizzas and drinks', 'https://placehold.co/600x400/png', 10000),
    ('Burger Combo', 'Combo deal with burger, fries, and drink', 'https://placehold.co/600x400/png', 8000),
    ('Party Pack Deal', 'Pack of 3 pizzas for a party', 'https://placehold.co/600x400/png', 7000);

