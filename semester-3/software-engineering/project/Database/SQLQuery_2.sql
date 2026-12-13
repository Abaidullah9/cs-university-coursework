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

  INSERT INTO Product (name, description, image_url, price, estimated_time, category, subcategory, discount_percent)
VALUES
    -- Pizza Category - Classic Pizza Subcategory
    ('Cheese Pizza', 'Classic cheese pizza with mozzarella', 'https://placehold.co/600x400/png', 2799, 20, 'pizza', 'classic_pizza', 5.00),
    ('Pepperoni Pizza', 'Classic pizza topped with pepperoni slices', 'https://placehold.co/600x400/png', 3657, 30, 'pizza', 'classic_pizza', 10.00),
    ('Mushroom Pizza', 'Pizza with mushrooms and mozzarella', 'https://placehold.co/600x400/png', 3220, 25, 'pizza', 'classic_pizza', 7.50),
    ('Margherita Pizza', 'Classic pizza with fresh basil and mozzarella', 'https://placehold.co/600x400/png', 3077, 20, 'pizza', 'classic_pizza', 5.00),
    ('Sausage Pizza', 'Pizza topped with Italian sausage and mozzarella', 'https://placehold.co/600x400/png', 3780, 30, 'pizza', 'classic_pizza', 8.00),
    ('Four Cheese Pizza', 'Pizza with a blend of mozzarella, cheddar, parmesan, and gouda', 'https://placehold.co/600x400/png', 4060, 25, 'pizza', 'classic_pizza', 7.50),
    ('BBQ Beef Pizza', 'Pizza topped with BBQ beef and onions', 'https://placehold.co/600x400/png', 4200, 30, 'pizza', 'classic_pizza', 6.00),
    ('Spinach Pizza', 'Pizza topped with fresh spinach and mozzarella', 'https://placehold.co/600x400/png', 3360, 20, 'pizza', 'classic_pizza', 4.00),
    ('Garlic Chicken Pizza', 'Pizza with garlic sauce and grilled chicken', 'https://placehold.co/600x400/png', 3917, 30, 'pizza', 'classic_pizza', 5.00),
    ('Meat Lover Pizza', 'Pizza with pepperoni, sausage, ham, and bacon', 'https://placehold.co/600x400/png', 4620, 35, 'pizza', 'classic_pizza', 10.00),
    ('Buffalo Chicken Pizza', 'Spicy buffalo sauce with grilled chicken', 'https://placehold.co/600x400/png', 4060, 30, 'pizza', 'classic_pizza', 8.50),

    -- Pizza Category - Specialty Pizza Subcategory
    ('BBQ Chicken Pizza', 'Pizza topped with BBQ chicken', 'https://placehold.co/600x400/png', 3917, 35, 'pizza', 'specialty_pizza', 8.00),
    ('Hawaiian Pizza', 'Pizza topped with ham and pineapple', 'https://placehold.co/600x400/png', 4050, 30, 'pizza', 'specialty_pizza', 7.50),
    ('Buffalo Chicken Pizza', 'Pizza with buffalo sauce and chicken', 'https://placehold.co/600x400/png', 3990, 30, 'pizza', 'specialty_pizza', 5.00),
    ('Chicken Alfredo Pizza', 'Pizza with creamy Alfredo sauce and grilled chicken', 'https://placehold.co/600x400/png', 4340, 35, 'pizza', 'specialty_pizza', 10.00),
    ('Meat Lovers Pizza', 'Pizza with pepperoni, sausage, and bacon', 'https://placehold.co/600x400/png', 4480, 35, 'pizza', 'specialty_pizza', 9.00),
    ('Philly Cheesesteak Pizza', 'Pizza topped with steak, onions, and peppers', 'https://placehold.co/600x400/png', 4620, 40, 'pizza', 'specialty_pizza', 7.50),
    ('Pesto Chicken Pizza', 'Pizza with pesto sauce, grilled chicken, and tomatoes', 'https://placehold.co/600x400/png', 4130, 30, 'pizza', 'specialty_pizza', 6.50),
    ('Tandoori Chicken Pizza', 'Pizza topped with tandoori chicken and onions', 'https://placehold.co/600x400/png', 4477, 35, 'pizza', 'specialty_pizza', 8.50),
    ('Shrimp Scampi Pizza', 'Pizza with garlic shrimp and mozzarella', 'https://placehold.co/600x400/png', 4760, 40, 'pizza', 'specialty_pizza', 9.50),
    ('Truffle Mushroom Pizza', 'Pizza with truffle oil, mushrooms, and parmesan', 'https://placehold.co/600x400/png', 5040, 35, 'pizza', 'specialty_pizza', 10.00),

    -- Pizza Category - Vegetarian Pizza Subcategory
    ('Veggie Pizza', 'Pizza with bell peppers, onions, and mushrooms', 'https://placehold.co/600x400/png', 3357, 20, 'pizza', 'vegetarian_pizza', 0.00),
    ('Margherita Pizza', 'Classic pizza with mozzarella and basil', 'https://placehold.co/600x400/png', 3077, 25, 'pizza', 'vegetarian_pizza', 5.00),
    ('Spinach and Feta Pizza', 'Pizza topped with spinach, feta cheese, and olives', 'https://placehold.co/600x400/png', 3500, 22, 'pizza', 'vegetarian_pizza', 3.00),
    ('Mediterranean Pizza', 'Pizza with artichokes, olives, and sun-dried tomatoes', 'https://placehold.co/600x400/png', 3780, 25, 'pizza', 'vegetarian_pizza', 6.00),
    ('Broccoli and Mushroom Pizza', 'Pizza topped with broccoli, mushrooms, and mozzarella', 'https://placehold.co/600x400/png', 3290, 20, 'pizza', 'vegetarian_pizza', 4.00),
    ('Four Cheese Vegetarian Pizza', 'Pizza with mozzarella, cheddar, parmesan, and blue cheese', 'https://placehold.co/600x400/png', 3920, 27, 'pizza', 'vegetarian_pizza', 7.50),
    ('Roasted Vegetable Pizza', 'Pizza with roasted zucchini, eggplant, and peppers', 'https://placehold.co/600x400/png', 3640, 22, 'pizza', 'vegetarian_pizza', 5.00),
    ('Garlic Spinach Pizza', 'Pizza with garlic sautéed spinach and mozzarella', 'https://placehold.co/600x400/png', 2940, 18, 'pizza', 'vegetarian_pizza', 2.00),
    ('Tomato and Basil Pizza', 'Pizza topped with fresh tomatoes, basil, and mozzarella', 'https://placehold.co/600x400/png', 3135, 20, 'pizza', 'vegetarian_pizza', 3.50),
    ('Zucchini Pizza', 'Pizza topped with zucchini slices, olives, and goat cheese', 'https://placehold.co/600x400/png', 3640, 23, 'pizza', 'vegetarian_pizza', 6.00),

    -- Pizza Category - Meat Lovers Pizza Subcategory
    ('Meat Lovers Pizza', 'Pizza with pepperoni, sausage, and bacon', 'https://placehold.co/600x400/png', 4480, 35, 'Pizza', 'meat_lover_pizzas', 9.00),
    ('Pepperoni & Sausage Pizza', 'Pizza topped with pepperoni and Italian sausage', 'https://placehold.co/600x400/png', 4340, 30, 'Pizza', 'meat_lover_pizzas', 8.00),
    ('BBQ Meat Feast Pizza', 'Pizza with BBQ sauce, chicken, and bacon', 'https://placehold.co/600x400/png', 4760, 35, 'Pizza', 'meat_lover_pizzas', 10.00),
    ('Supreme Meat Pizza', 'Pizza with ham, pepperoni, sausage, and ground beef', 'https://placehold.co/600x400/png', 5040, 40, 'Pizza', 'meat_lover_pizzas', 12.00),
    ('Bacon & Ham Pizza', 'Pizza with crispy bacon and ham', 'https://placehold.co/600x400/png', 4197, 30, 'Pizza', 'meat_lover_pizzas', 7.50),
    ('Spicy Meat Pizza', 'Pizza topped with spicy sausage, pepperoni, and jalapenos', 'https://placehold.co/600x400/png', 4620, 35, 'Pizza', 'meat_lover_pizzas', 9.00),
    ('Four Meat Pizza', 'Pizza with sausage, ham, bacon, and ground beef', 'https://placehold.co/600x400/png', 4900, 40, 'Pizza', 'meat_lover_pizzas', 11.00),
    ('Italian Meat Pizza', 'Pizza with Italian sausage, salami, and prosciutto', 'https://placehold.co/600x400/png', 5180, 35, 'Pizza', 'meat_lover_pizzas', 10.50),
    ('Steak & Bacon Pizza', 'Pizza with steak slices and crispy bacon', 'https://placehold.co/600x400/png', 5320, 40, 'Pizza', 'meat_lover_pizzas', 13.00),
    ('Bacon Explosion Pizza', 'Pizza loaded with bacon, sausage, and ham', 'https://placehold.co/600x400/png', 5600, 45, 'Pizza', 'meat_lover_pizzas', 15.00);

    INSERT INTO Product (name, description, image_url, price, estimated_time, category, subcategory, discount_percent)
VALUES
    ------for beef burgers---
    ('Beef Burger', 'Juicy beef burger with cheese and onions', 'https://placehold.co/600x400/png', 2799, 15, 'burgers', 'Beef', 0.00),
    ('Double Beef Burger', 'Double patty beef burger', 'https://placehold.co/600x400/png', 3500, 20, 'burgers', 'Beef', 7.50),
    ('Spicy Beef Burger', 'Beef burger with spicy sauce and jalapenos', 'https://placehold.co/600x400/png', 3077, 15, 'burgers', 'Beef', 5.00),
    ('BBQ Beef Burger', 'Beef burger with barbecue sauce and caramelized onions', 'https://placehold.co/600x400/png', 3220, 20, 'burgers', 'Beef', 6.00),
    ('Classic Beef Burger', 'Simple beef burger with lettuce, tomato, and pickles', 'https://placehold.co/600x400/png', 2517, 12, 'burgers', 'Beef', 3.00),
    ('Bacon Beef Burger', 'Beef burger with crispy bacon and cheese', 'https://placehold.co/600x400/png', 3642, 15, 'burgers', 'Beef', 8.00),
    ('Avocado Beef Burger', 'Beef burger with avocado slices and chipotle mayo', 'https://placehold.co/600x400/png', 3780, 18, 'burgers', 'Beef', 4.00),
    ('Swiss Beef Burger', 'Beef burger with Swiss cheese and mushrooms', 'https://placehold.co/600x400/png', 3360, 15, 'burgers', 'Beef', 6.00),
    ('Onion Ring Beef Burger', 'Beef burger topped with onion rings and BBQ sauce', 'https://placehold.co/600x400/png', 3357, 18, 'burgers', 'Beef', 5.50),
    ('Ultimate Beef Burger', 'Triple patty beef burger with all the toppings', 'https://placehold.co/600x400/png', 4759, 25, 'burgers', 'Beef', 10.00),

    ------for chicken_burgers---
    ('Grilled Chicken Burger', 'Grilled chicken burger with lettuce and mayo', 'https://placehold.co/600x400/png', 2517, 15, 'burgers', 'chicken_burgers', 5.00),
    ('Spicy Chicken Burger', 'Spicy chicken patty with jalapenos and hot sauce', 'https://placehold.co/600x400/png', 2666, 15, 'burgers', 'chicken_burgers', 3.50),
    ('Crispy Chicken Burger', 'Crispy fried chicken burger with coleslaw', 'https://placehold.co/600x400/png', 2799, 20, 'burgers', 'chicken_burgers', 6.00),
    ('BBQ Chicken Burger', 'Chicken burger with BBQ sauce and cheddar cheese', 'https://placehold.co/600x400/png', 2940, 18, 'burgers', 'chicken_burgers', 4.00),
    ('Buffalo Chicken Burger', 'Chicken burger with buffalo sauce and blue cheese', 'https://placehold.co/600x400/png', 3080, 20, 'burgers', 'chicken_burgers', 5.50),
    ('Double Chicken Burger', 'Double chicken patties with cheese and lettuce', 'https://placehold.co/600x400/png', 3500, 25, 'burgers', 'chicken_burgers', 7.00),
    ('Honey Mustard Chicken Burger', 'Grilled chicken burger with honey mustard sauce', 'https://placehold.co/600x400/png', 3077, 15, 'burgers', 'chicken_burgers', 5.00),
    ('Teriyaki Chicken Burger', 'Chicken burger with teriyaki sauce and pineapple', 'https://placehold.co/600x400/png', 3220, 20, 'burgers', 'chicken_burgers', 6.00),
    ('Avocado Chicken Burger', 'Grilled chicken burger with avocado and Swiss cheese', 'https://placehold.co/600x400/png', 3360, 18, 'burgers', 'chicken_burgers', 4.50),
    ('Mediterranean Chicken Burger', 'Chicken burger with feta cheese, olives, and tzatziki', 'https://placehold.co/600x400/png', 3357, 20, 'burgers', 'chicken_burgers', 6.50),

    ------for veggie_burgers---
    ('Classic Veggie Burger', 'Plant-based patty with lettuce, tomato, and pickles', 'https://placehold.co/600x400/png', 2517, 15, 'burgers', 'veggie_burgers', 5.00),
    ('Spicy Veggie Burger', 'Spicy plant-based patty with jalapenos and hot sauce', 'https://placehold.co/600x400/png', 2666, 15, 'burgers', 'veggie_burgers', 6.00),
    ('BBQ Veggie Burger', 'Veggie patty with BBQ sauce and vegan cheese', 'https://placehold.co/600x400/png', 2799, 20, 'burgers', 'veggie_burgers', 7.00),
    ('Mushroom Veggie Burger', 'Grilled mushrooms and plant-based patty with Swiss cheese', 'https://placehold.co/600x400/png', 2940, 18, 'burgers', 'veggie_burgers', 4.50),
    ('Falafel Veggie Burger', 'Falafel patty with hummus and cucumber slices', 'https://placehold.co/600x400/png', 2799, 15, 'burgers', 'veggie_burgers', 5.50),
    ('Mediterranean Veggie Burger', 'Veggie patty with feta, olives, and tzatziki sauce', 'https://placehold.co/600x400/png', 3077, 20, 'burgers', 'veggie_burgers', 6.00),
    ('Avocado Veggie Burger', 'Veggie patty with avocado, lettuce, and vegan mayo', 'https://placehold.co/600x400/png', 3220, 18, 'burgers', 'veggie_burgers', 6.50),
    ('Southwest Veggie Burger', 'Spicy black bean patty with corn salsa and guacamole', 'https://placehold.co/600x400/png', 2940, 20, 'burgers', 'veggie_burgers', 5.00),
    ('Thai Veggie Burger', 'Veggie patty with peanut sauce and pickled vegetables', 'https://placehold.co/600x400/png', 3357, 20, 'burgers', 'veggie_burgers', 7.50),
    ('Portobello Veggie Burger', 'Grilled Portobello mushroom cap with arugula and pesto', 'https://placehold.co/600x400/png', 3360, 25, 'burgers', 'veggie_burgers', 6.00),

    ('Bacon BBQ Burger', 'Juicy beef burger topped with bacon and BBQ sauce', 'https://placehold.co/600x400/png', 3642, 15, 'burgers', 'specialty_burgers', 10.00),
    ('Mushroom Swiss Burger', 'Beef burger topped with sautéed mushrooms and Swiss cheese', 'https://placehold.co/600x400/png', 3357, 15, 'burgers', 'specialty_burgers', 5.00),
    ('Blue Cheese Burger', 'Beef burger with blue cheese crumbles and caramelized onions', 'https://placehold.co/600x400/png', 3780, 20, 'burgers', 'specialty_burgers', 7.00),
    ('Avocado Bacon Burger', 'Beef burger topped with fresh avocado and crispy bacon', 'https://placehold.co/600x400/png', 3920, 20, 'burgers', 'specialty_burgers', 8.00),
    ('Spicy Jalapeño Burger', 'Beef burger with jalapeños, pepper jack cheese, and spicy mayo', 'https://placehold.co/600x400/png', 3220, 15, 'burgers', 'specialty_burgers', 5.00),
    ('Fried Egg Burger', 'Beef burger topped with a fried egg and Sriracha sauce', 'https://placehold.co/600x400/png', 3500, 20, 'burgers', 'specialty_burgers', 6.00),
    ('Teriyaki Burger', 'Beef burger with teriyaki sauce, grilled pineapple, and Swiss cheese', 'https://placehold.co/600x400/png', 3642, 25, 'burgers', 'specialty_burgers', 5.50),
    ('Buffalo Chicken Burger', 'Spicy chicken burger tossed in buffalo sauce with blue cheese dressing', 'https://placehold.co/600x400/png', 3357, 15, 'burgers', 'specialty_burgers', 7.00),
    ('Cajun Burger', 'Spiced beef burger with Cajun seasoning and remoulade sauce', 'https://placehold.co/600x400/png', 3500, 20, 'burgers', 'specialty_burgers', 5.00),
    ('Pesto Chicken Burger', 'Grilled chicken burger topped with basil pesto and mozzarella', 'https://placehold.co/600x400/png', 3360, 15, 'burgers', 'specialty_burgers', 6.50);


-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
----
INSERT INTO Product (name, description, image_url, price, estimated_time, category, subcategory, discount_percent)
VALUES
    ('Sprite', 'Chilled can of Sprite, a refreshing lemon-lime soda', 'https://example.com/sprite.jpg', 1.99, 5, 'drinks', 'soft_drinks', 0.00),
    ('Fanta', 'Chilled can of Fanta, a fruity orange soda', 'https://example.com/fanta.jpg', 1.99, 5, 'drinks', 'soft_drinks', 0.00),
    ('Dr Pepper', 'Chilled can of Dr Pepper, a unique blend of flavors', 'https://example.com/dr_pepper.jpg', 1.99, 5, 'drinks', 'soft_drinks', 0.00),
    ('7UP', 'Chilled can of 7UP, a lemon-lime flavored soda', 'https://example.com/7up.jpg', 1.99, 5, 'drinks', 'soft_drinks', 0.00),
    ('Root Beer', 'Chilled bottle of root beer, a classic soda with a unique taste', 'https://example.com/root_beer.jpg', 2.50, 5, 'drinks', 'soft_drinks', 0.00),
    ('Ginger Ale', 'Chilled can of ginger ale, a refreshing ginger-flavored soda', 'https://example.com/ginger_ale.jpg', 2.00, 5, 'drinks', 'soft_drinks', 0.00),
    ('Cream Soda', 'Chilled bottle of cream soda, a sweet and creamy soda', 'https://example.com/cream_soda.jpg', 2.00, 5, 'drinks', 'soft_drinks', 0.00),
    ('Sierra Mist', 'Chilled can of Sierra Mist, a lemon-lime soda', 'https://example.com/sierra_mist.jpg', 1.99, 5, 'drinks', 'soft_drinks', 0.00),
    ('Caffeine-Free Diet Coke', 'Caffeine-free version of Diet Coke', 'https://example.com/caffeine_free_diet_coke.jpg', 2.00, 5, 'drinks', 'soft_drinks', 0.00),
    ('Cherry Coke', 'Chilled can of Cherry Coke, a fruity twist on classic Coke', 'https://example.com/cherry_coke.jpg', 1.99, 5, 'drinks', 'soft_drinks', 0.00),
    
    ('Apple Juice', 'Freshly squeezed apple juice', 'https://example.com/apple_juice.jpg', 3.50, 6, 'drinks', 'juices', 0.00),
    ('Grape Juice', 'Pure grape juice with no added sugar', 'https://example.com/grape_juice.jpg', 3.99, 6, 'drinks', 'juices', 0.00),
    ('Pineapple Juice', 'Refreshing pineapple juice, perfect for summer', 'https://example.com/pineapple_juice.jpg', 3.50, 6, 'drinks', 'juices', 0.00),
    ('Mango Juice', 'Delicious mango juice made from ripe mangoes', 'https://example.com/mango_juice.jpg', 4.00, 6, 'drinks', 'juices', 0.00),
    ('Carrot Juice', 'Nutritious carrot juice with a hint of ginger', 'https://example.com/carrot_juice.jpg', 3.50, 6, 'drinks', 'juices', 0.00),
    ('Orange Juice', 'Freshly squeezed orange juice, rich in vitamin C', 'https://example.com/orange_juice.jpg', 3.50, 6, 'drinks', 'juices', 0.00),
    ('Tomato Juice', 'Fresh tomato juice, a great source of antioxidants', 'https://example.com/tomato_juice.jpg', 2.99, 6, 'drinks', 'juices', 0.00),
    ('Mixed Fruit Juice', 'A blend of various fruits for a refreshing taste', 'https://example.com/mixed_fruit_juice.jpg', 4.50, 6, 'drinks', 'juices', 0.00),
    ('Cranberry Juice', 'Tangy cranberry juice, great for health', 'https://example.com/cranberry_juice.jpg', 3.99, 6, 'drinks', 'juices', 0.00),
    ('Peach Juice', 'Sweet and juicy peach juice, perfect for any time', 'https://example.com/peach_juice.jpg', 3.50, 6, 'drinks', 'juices', 0.00),

    ('Chocolate Milkshake', 'Creamy milkshake made with rich chocolate ice cream', 'https://example.com/chocolate_milkshake.jpg', 4.99, 5, 'drinks', 'milkshakes', 0.00),
    ('Vanilla Milkshake', 'Classic vanilla milkshake with whipped cream', 'https://example.com/vanilla_milkshake.jpg', 4.50, 5, 'drinks', 'milkshakes', 0.00),
    ('Strawberry Milkshake', 'Delicious milkshake made with fresh strawberries', 'https://example.com/strawberry_milkshake.jpg', 4.99, 5, 'drinks', 'milkshakes', 0.00),
    ('Oreo Milkshake', 'Rich milkshake blended with Oreo cookies', 'https://example.com/oreo_milkshake.jpg', 5.50, 5, 'drinks', 'milkshakes', 0.00),
    ('Mint Chocolate Chip Milkshake', 'Refreshing mint milkshake with chocolate chips', 'https://example.com/mint_chocolate_milkshake.jpg', 5.00, 5, 'drinks', 'milkshakes', 0.00),
    ('Mango Milkshake', 'Tropical mango milkshake, perfect for summer', 'https://example.com/mango_milkshake.jpg', 4.99, 5, 'drinks', 'milkshakes', 0.00),
    ('Peanut Butter Milkshake', 'Creamy milkshake with rich peanut butter flavor', 'https://example.com/peanut_butter_milkshake.jpg', 5.50, 5, 'drinks', 'milkshakes', 0.00),
    ('Caramel Milkshake', 'Sweet milkshake topped with caramel drizzle', 'https://example.com/caramel_milkshake.jpg', 5.00, 5, 'drinks', 'milkshakes', 0.00),
    ('Cookies and Cream Milkshake', 'Milkshake with cookies and cream flavor', 'https://example.com/cookies_and_cream_milkshake.jpg', 5.50, 5, 'drinks', 'milkshakes', 0.00),
    ('Coffee Milkshake', 'Rich coffee-flavored milkshake for coffee lovers', 'https://example.com/coffee_milkshake.jpg', 5.00, 5, 'drinks', 'milkshakes', 0.00),

    ('Tropical Mango Smoothie', 'Refreshing smoothie made with mango and coconut', 'https://example.com/tropical_mango_smoothie.jpg', 5.99, 5, 'drinks', 'smoothies', 0.00),
    ('Berry Blast Smoothie', 'Delicious blend of mixed berries with yogurt', 'https://example.com/berry_blast_smoothie.jpg', 5.50, 5, 'drinks', 'smoothies', 0.00),
    ('Green Smoothie', 'Nutritious smoothie with spinach, kale, and banana', 'https://example.com/green_smoothie.jpg', 6.00, 5, 'drinks', 'smoothies', 0.00),
    ('Peach Banana Smoothie', 'Sweet and creamy smoothie with peaches and bananas', 'https://example.com/peach_banana_smoothie.jpg', 5.50, 5, 'drinks', 'smoothies', 0.00),
    ('Strawberry Banana Smoothie', 'Classic smoothie made with strawberries and bananas', 'https://example.com/strawberry_banana_smoothie.jpg', 5.00, 5, 'drinks', 'smoothies', 0.00),
    ('Pineapple Coconut Smoothie', 'Tropical smoothie with pineapple and coconut milk', 'https://example.com/pineapple_coconut_smoothie.jpg', 5.99, 5, 'drinks', 'smoothies', 0.00),
    ('Chocolate Banana Smoothie', 'Rich smoothie made with chocolate and banana', 'https://example.com/chocolate_banana_smoothie.jpg', 6.50, 5, 'drinks', 'smoothies', 0.00),
    ('Berry Green Smoothie', 'Healthy smoothie with berries and greens', 'https://example.com/berry_green_smoothie.jpg', 6.00, 5, 'drinks', 'smoothies', 0.00),
    ('Avocado Smoothie', 'Creamy smoothie made with avocado and honey', 'https://example.com/avocado_smoothie.jpg', 6.00, 5, 'drinks', 'smoothies', 0.00),
    ('Matcha Green Tea Smoothie', 'Energizing smoothie with matcha and banana', 'https://example.com/matcha_green_tea_smoothie.jpg', 6.50, 5, 'drinks', 'smoothies', 0.00)
    ;
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
INSERT INTO Product (name, description, image_url, price, estimated_time, category, subcategory, discount_percent)
VALUES
    ('Chocolate Fudge Cake', 'Rich and moist chocolate fudge cake', 'https://example.com/chocolate_fudge_cake.jpg', 6.99, 10, 'desserts', 'cakes_pastries', 0.00),
    ('Vanilla Cream Puff', 'Delicious cream puff filled with vanilla custard', 'https://example.com/vanilla_cream_puff.jpg', 3.50, 5, 'desserts', 'cakes_pastries', 0.00),
    ('Red Velvet Cake', 'Classic red velvet cake with cream cheese frosting', 'https://example.com/red_velvet_cake.jpg', 7.50, 15, 'desserts', 'cakes_pastries', 0.00),
    ('Lemon Tart', 'Tangy lemon tart with a buttery crust', 'https://example.com/lemon_tart.jpg', 4.99, 8, 'desserts', 'cakes_pastries', 0.00),
    ('Carrot Cake', 'Moist carrot cake with cream cheese frosting', 'https://example.com/carrot_cake.jpg', 6.50, 10, 'desserts', 'cakes_pastries', 0.00),
    ('Pistachio Baklava', 'Sweet pastry filled with pistachios and honey', 'https://example.com/pistachio_baklava.jpg', 5.99, 8, 'desserts', 'cakes_pastries', 0.00),
    ('Cheesecake', 'Creamy cheesecake with a graham cracker crust', 'https://example.com/cheesecake.jpg', 6.99, 10, 'desserts', 'cakes_pastries', 0.00),
    ('Fruit Tart', 'Fresh fruit tart with pastry cream', 'https://example.com/fruit_tart.jpg', 5.50, 8, 'desserts', 'cakes_pastries', 0.00),
    ('Brownie Sundae', 'Rich brownie topped with ice cream and chocolate sauce', 'https://example.com/brownie_sundae.jpg', 5.99, 10, 'desserts', 'cakes_pastries', 0.00),
    ('Apple Strudel', 'Delicious apple strudel with cinnamon and raisins', 'https://example.com/apple_strudel.jpg', 4.99, 8, 'desserts', 'cakes_pastries', 0.00),

    ('Vanilla Ice Cream', 'Classic vanilla ice cream made with real vanilla beans', 'https://example.com/vanilla_ice_cream.jpg', 3.99, 5, 'desserts', 'Ice_Creams', 0.00),
    ('Chocolate Ice Cream', 'Rich and creamy chocolate ice cream', 'https://example.com/chocolate_ice_cream.jpg', 3.99, 5, 'desserts', 'Ice_Creams', 0.00),
    ('Strawberry Ice Cream', 'Delicious strawberry ice cream made with fresh strawberries', 'https://example.com/strawberry_ice_cream.jpg', 4.50, 5, 'desserts', 'Ice_Creams', 0.00),
    ('Mint Chocolate Chip Ice Cream', 'Refreshing mint ice cream with chocolate chips', 'https://example.com/mint_chocolate_chip.jpg', 4.25, 5, 'desserts', 'Ice_Creams', 0.00),
    ('Cookies and Cream', 'Creamy vanilla ice cream with chocolate cookies', 'https://example.com/cookies_and_cream.jpg', 4.50, 5, 'desserts', 'Ice_Creams', 0.00),
    ('Pistachio Ice Cream', 'Creamy ice cream with pistachio nuts', 'https://example.com/pistachio_ice_cream.jpg', 4.75, 5, 'desserts', 'Ice_Creams', 0.00),
    ('Coffee Ice Cream', 'Rich coffee-flavored ice cream', 'https://example.com/coffee_ice_cream.jpg', 4.25, 5, 'desserts', 'Ice_Creams', 0.00),
    ('Mango Sorbet', 'Refreshing mango sorbet made with real mangoes', 'https://example.com/mango_sorbet.jpg', 3.99, 5, 'desserts', 'Ice_Creams', 0.00),
    ('Rocky Road Ice Cream', 'Chocolate ice cream with marshmallows and almonds', 'https://example.com/rocky_road.jpg', 4.50, 5, 'desserts', 'Ice_Creams', 0.00),
    ('Butter Pecan Ice Cream', 'Creamy butter pecan ice cream with roasted pecans', 'https://example.com/butter_pecan.jpg', 4.75, 5, 'desserts', 'Ice_Creams', 0.00),

    ('Apple Pie', 'Warm apple pie with a flaky crust and cinnamon', 'https://example.com/apple_pie.jpg', 4.99, 12, 'desserts', 'pies', 5.00),
    ('Cherry Pie', 'Delicious cherry pie with a sweet cherry filling', 'https://example.com/cherry_pie.jpg', 5.50, 12, 'desserts', 'pies', 0.00),
    ('Pumpkin Pie', 'Classic pumpkin pie with a spiced filling', 'https://example.com/pumpkin_pie.jpg', 5.99, 15, 'desserts', 'pies', 0.00),
    ('Pecan Pie', 'Rich pecan pie with a gooey filling', 'https://example.com/pecan_pie.jpg', 6.50, 15, 'desserts', 'pies', 0.00),
    ('Key Lime Pie', 'Tart key lime pie with a graham cracker crust', 'https://example.com/key_lime_pie.jpg', 5.99, 12, 'desserts', 'pies', 0.00),
    ('Blueberry Pie', 'Fresh blueberry pie with a sweet filling', 'https://example.com/blueberry_pie.jpg', 5.50, 12, 'desserts', 'pies', 0.00),
    ('Chocolate Cream Pie', 'Decadent chocolate cream pie with whipped topping', 'https://example.com/chocolate_cream_pie.jpg', 6.00, 15, 'desserts', 'pies', 0.00),
    ('Banana Cream Pie', 'Creamy banana pie topped with whipped cream', 'https://example.com/banana_cream_pie.jpg', 5.50, 12, 'desserts', 'pies', 0.00),
    ('Peach Pie', 'Sweet peach pie with a buttery crust', 'https://example.com/peach_pie.jpg', 5.50, 12, 'desserts', 'pies', 0.00),
    ('Lemon Meringue Pie', 'Tangy lemon pie topped with fluffy meringue', 'https://example.com/lemon_meringue_pie.jpg', 6.50, 15, 'desserts', 'pies', 0.00),

    ('Tiramisu', 'Classic Italian dessert made with coffee-soaked ladyfingers and mascarpone', 'https://example.com/tiramisu.jpg', 6.99, 10, 'desserts', 'specialty_desserts', 0.00),
    ('Pavlova', 'Light meringue dessert topped with fresh fruits and whipped cream', 'https://example.com/pavlova.jpg', 7.50, 15, 'desserts', 'specialty_desserts', 0.00),
    ('Baklava', 'Sweet pastry made of layers of filo filled with nuts and honey', 'https://example.com/baklava.jpg', 5.99, 10, 'desserts', 'specialty_desserts', 5.00),
    ('Cheesecake', 'Creamy cheesecake with a graham cracker crust', 'https://example.com/cheesecake.jpg', 6.50, 12, 'desserts', 'specialty_desserts', 0.00),
    ('Creme Brulee', 'Rich custard topped with a layer of hard caramel', 'https://example.com/creme_brulee.jpg', 7.00, 15, 'desserts', 'specialty_desserts', 0.00),
    ('Chocolate Fondant', 'Molten chocolate cake with a gooey center', 'https://example.com/chocolate_fondant.jpg', 7.50, 12, 'desserts', 'specialty_desserts', 0.00),
    ('Panna Cotta', 'Creamy Italian dessert topped with fruit sauce', 'https://example.com/panna_cotta.jpg', 6.00, 10, 'desserts', 'specialty_desserts', 0.00),
    ('Fruit Tart', 'Tart filled with custard and topped with fresh seasonal fruits', 'https://example.com/fruit_tart.jpg', 6.99, 15, 'desserts', 'specialty_desserts', 0.00),
    ('Chocolate Mousse', 'Rich and creamy chocolate mousse dessert', 'https://example.com/chocolate_mousse.jpg', 6.50, 10, 'desserts', 'specialty_desserts', 0.00),
    ('Lava Cake', 'Warm chocolate cake with a molten center', 'https://example.com/lava_cake.jpg', 7.00, 12, 'desserts', 'specialty_desserts', 0.00)
    ;



-- Insert sample ratings for products
INSERT INTO ProductRating (product_id, rating)
VALUES
    (1, 4.5),
    (2, 4.0),
    (3, 4.8),
    (4, 3.9),
    (5, 4.2);
--------------------------
-- Insert deals into the Deal table
INSERT INTO Deal (name, description, image_url, price)
VALUES
    ('Family Feast Deal', 'Family meal with 2 pizzas and drinks', 'https://placehold.co/600x400/png', 10000),
    ('Burger Combo', 'Combo deal with burger, fries, and drink', 'https://placehold.co/600x400/png', 8000),
    ('Party Pack Deal', 'Pack of 3 pizzas for a party', 'https://placehold.co/600x400/png', 7000);
-------------------------
-- Associate deals with products in the DealProduct table
INSERT INTO DealProduct (deal_id, product_id)
VALUES
    (1, 1), -- Family Feast includes Pepperoni Pizza
    (1, 5), -- Family Feast includes Hawaiian Pizza
    (2, 6), -- Burger Combo includes Beef Burger
    (3, 1), -- Party Pack includes Pepperoni Pizza
    (3, 3); -- Party Pack includes BBQ Chicken Pizza
-------------------------
-- Insert branch data into Branch table
INSERT INTO Branch (name)
VALUES
    ('Downtown Branch'),
    ('Uptown Branch'),
    ('Suburban Branch');
----------------------------
-- Insert user accounts into Account table
INSERT INTO Account (username, password, branch_id, acc_type)
VALUES
    ('admin1', 'adminPass', NULL, 'admin'),
    ('manager1', 'managerPass', 1, 'manager'),
    ('manager2', 'managerPass', 2, 'manager');
-- Insert sitting tables into SittingTable table
------------------------------
INSERT INTO SittingTable (branch_id)
VALUES
    (1),
    (2),
    (3);
------------------------------
-- Insert sample orders into PlacedOrder table
INSERT INTO PlacedOrder (product_id, table_id, branch_id, quantity, total_price, order_date, estimated_time, description)
VALUES
    (1, 1, 1, 2, 25.98, CURRENT_DATE, 30, 'Order for Pepperoni Pizza'),
    (3, 2, 2, 1, 13.99, CURRENT_DATE, 35, 'Order for BBQ Chicken Pizza'),
    (6, 3, 3, 3, 29.97, CURRENT_DATE, 15, 'Order for Beef Burger'),
    (8, 1, 1, 1, 7.99, CURRENT_DATE, 12, 'Order for Veggie Burger');
------------------------------
-- Insert statuses for the placed orders
INSERT INTO OrderStatus (order_id, status)
VALUES
    (1, 'in_progress'),
    (2, 'pending'),
    (3, 'completed'),
    (4, 'pending');
------------------------------
-- Insert payments for the placed orders
INSERT INTO Payment (order_id, amount)
VALUES
    (1, 25.98),
    (2, 13.99),
    (3, 29.97),
    (4, 7.99);
------------------------------ Insert stock information for products
INSERT INTO IsOutOfStock (product_id, branch_id)
VALUES
    (1, 2),  -- Pepperoni Pizza is out of stock in Uptown Branch
    (5, 3);  -- Hawaiian Pizza is out of stock in Suburban Branch
----------------------------
-- Insert customer feedback for orders
INSERT INTO Feedback (order_id, rating)
VALUES
    (1, 4.5),
    (2, 3.9),
    (3, 4.8),
    (4, 3.7);