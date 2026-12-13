### Use Cases for Automated Food Ordering System

---

#### **1. Use Case: Reserve Table**
**Function Name:**  
Reserve Table

**Primary Actor:**  
Customer

**Trigger:**  
The customer wants to reserve a table in the restaurant.

**Goal:**  
To successfully reserve a table for the customer.

**Precondition:**  
- The customer must not have already reserved a table.

**Postcondition:**  
- The customer’s table is reserved.

**Basic Flow:**
1. The customer opens the restaurant application and         navigates to the "Reserve Table" section.
2. The system displays a list of available tables.
3. The customer selects a table.
4. The system confirms the reservation.

**Alternate Flow:**  
- If no tables are available, the system notifies the customer that all tables are currently occupied.

**Quality Requirements:**  
- The reservation process must be quick and intuitive for customers.
- The system should handle multiple customers attempting to reserve tables simultaneously.

**Exception:**  
- If a technical issue occurs during the reservation process, the system should display an error message and provide guidance on the next steps.

---
#### **2. Use Case: View Home Page**
**Function Name:**  
View Home Page

**Primary Actor:**  
Customer

**Trigger:**  
The customer wants to browse the food products and deals available in the restaurant.

**Goal:**  
To display the Home Page to the customer.

**Precondition:**  
- The customer has successfully reserved a table.

**Postcondition:**  
- The customer is able to browse food products and deals.

**Basic Flow:**
1. The customer selects the "View Home Page" option from the system interface.
2. The system displays the categories of food products and available deals.
3. The customer can view the details of each food product.

**Quality Requirements:**  
- The Home Page display should be responsive and easy to navigate.
- The Home Page should update in real-time if new products or deals are added.

**Exception:**  
- If there is an issue with retrieving the Home Page (e.g., server error), the system should display a user-friendly error message.


---

#### **3. Use Case: Place Order**
**Function Name:**  
Place Order

**Primary Actor:**  
Customer

**Trigger:**  
The customer wants to order food from the restaurant’s menu.

**Goal:**  
To allow the customer to place an order.

**Precondition:**  
- The customer has successfully reserved a table and viewed the menu.

**Postcondition:**  
- The customer’s order is successfully placed and sent to the counter.

**Basic Flow:**
1. The customer selects food items from the menu.
2. The customer reviews the selected items and confirms the order.
3. The system validates the order and sends it to the counter.
4. The system displays the order confirmation and total price.

**Alternate Flow:**  
- If the selected items are unavailable, the system notifies the customer and prompts them to modify the order.

**Quality Requirements:**  
- The ordering process should be fast and error-free.
- The system should reflect any changes in order availability in real-time.

**Exception:**  
- If the order cannot be processed due to system issues, the system should display an error message and prompt the customer to retry.

---

#### **4. Use Case: Make Payment**
**Function Name:**  
Make Payment

**Primary Actor:**  
Customer

**Trigger:**  
The customer wants to pay for their order after placing the order.

**Goal:**  
To allow the customer to pay the total bill for the order.

**Precondition:**  
- The customer has successfully placed an order.

**Postcondition:**  
- The customer’s payment is processed, and the order is marked as complete.

**Basic Flow:**
1. The customer selects the "Pay" option from the system.
2. The system displays the total bill.
3. The customer selects a payment method (e.g., card, mobile payment).
4. The system processes the payment and confirms it.
5. The system marks the order as completed.

**Quality Requirements:**  
- The payment process should be secure and handle different payment methods.
- Payment processing should occur in real-time.

**Exception:**  
- If a payment error occurs, the system should display an appropriate message and guide the customer to retry or choose an alternate payment method.

---

#### **5. Use Case: Admin Sign Up**
**Function Name:**  
Admin Sign Up

**Primary Actor:**  
Admin

**Trigger:**  
The admin wants to create an account for the system.

**Goal:**  
To allow the admin to sign up and create an account for managing the restaurant.

**Precondition:**  
- The admin does not already have an account.

**Postcondition:**  
- The admin’s account is created and stored in the system.

**Basic Flow:**
1. The admin selects the "Sign Up" option.
2. The system prompts for required information (e.g., name, email, password).
3. The admin submits the information.
4. The system validates the information and creates the account.
5. The system confirms the account creation.

**Quality Requirements:**  
- The sign-up process should ensure secure account creation and data storage.
- The system should verify that no duplicate accounts exist.

**Exception:**  
- If an issue occurs during the sign-up process (e.g., network failure), the system should display an error message and prompt the admin to retry.

---

#### **6. Use Case: Admin Sign In**
**Function Name:**  
Admin Sign In

**Primary Actor:**  
Admin

**Trigger:**  
The admin wants to log in to manage the system.

**Goal:**  
To allow the admin to log into the system and access administrative functions.

**Precondition:**  
- The admin has successfully signed up for an account.

**Postcondition:**  
- The admin is logged into the system.

**Basic Flow:**
1. The admin selects the "Sign In" option.
2. The system prompts for the admin’s email and password.
3. The admin enters the credentials.
4. The system validates the credentials.
5. The system grants access to the admin’s dashboard.

**Quality Requirements:**  
- The sign-in process should be secure and support encryption for login credentials.

**Exception:**  
- If login fails (e.g., incorrect credentials), the system prompts the admin to retry or reset their password.

---

#### **7. Use Case: Manager Sign Up**
**Function Name:**  
Manager Sign Up

**Primary Actor:**  
Manager

**Trigger:**  
The manager wants to create an account for their restaurant branch.

**Goal:**  
To allow the manager to sign up and create an account for managing orders in their branch.

**Precondition:**  
- The manager does not already have an account.

**Postcondition:**  
- The manager’s account is created and stored in the system.

**Basic Flow:**
1. The manager selects "Sign Up."
2. The system prompts for required details (e.g., name, branch, email).
3. The manager submits the information.
4. The system validates and creates the account.
5. The system confirms the account creation.

**Quality Requirements:**  
- The system should ensure secure account creation and prevent duplicate manager accounts.

**Exception:**  
- If the system encounters an error during sign-up, it will notify the manager and prompt them to retry.

---

#### **8. Use Case: Manager Sign In**
**Function Name:**  
Manager Sign In

**Primary Actor:**  
Manager

**Trigger:**  
The manager wants to log in to the system to manage orders.

**Goal:**  
To allow the manager to log into the system and view/manage orders.

**Precondition:**  
- The manager has an account.

**Postcondition:**  
- The manager is logged in and can manage orders.

**Basic Flow:**
1. The manager selects the "Sign In" option.
2. The system prompts for the manager’s credentials.
3. The manager enters the email and password.
4. The system validates the credentials and grants access.

**Quality Requirements:**  
- The login process should ensure secure authentication for managers.

**Exception:**  
- If login fails, the system prompts the manager to retry or recover their account.

---

#### **9. Use Case: Admin Manage Products**
**Function Name:**  
Manage Products

**Primary Actor:**  
Admin

**Trigger:**  
The admin wants to add, update, or delete food products or deals.

**Goal:**  
To allow the admin to manage the restaurant’s food products and deals.

**Precondition:**  
- The admin is logged into the system.

**Postcondition:**  
- The system updates the inventory based on the admin’s changes.

**Basic Flow:**
1. The admin navigates to the "Manage Products" section.
2. The system displays the current list of food products and deals.
3. The admin selects to add, update, or delete a product or deal.
4. The system prompts for the relevant information.
5. The admin submits the changes.
6. The system updates the inventory and confirms the changes.

**Quality Requirements:**  
- The product management process should be user-friendly and secure.
- Changes should reflect in real-time across the system.

**Exception:**  
- If the system fails to update or retrieve data, it should notify the admin and allow them to retry.

---

#### **10. Use Case: Manager View Orders**
**Function Name:**  
View Orders

**Primary Actor:**  
Manager

**Trigger:**  
The manager wants to view the list of current and past customer orders.

**Goal:**  
To allow the manager to monitor and manage customer orders.

**Precondition:**  
- The manager is logged into the system.

**Postcondition:**  
- The manager views a list of orders and can take actions based on order status.

**Basic Flow:**
1. The manager selects "View Orders."
2. The system displays a list of current and past orders, including order status.
3

. The manager can filter orders by status, date, or customer.
4. The system updates the status of orders in real-time as they are fulfilled.

**Quality Requirements:**  
- The order list should be updated in real-time, and the interface should be responsive.

**Exception:**  
- If there is an issue retrieving orders, the system will display an error message and prompt the manager to retry.

--- 

These use cases form the backbone of the **Automated Food Ordering System**, allowing customers, admins, and managers to efficiently interact with the restaurant’s operations.