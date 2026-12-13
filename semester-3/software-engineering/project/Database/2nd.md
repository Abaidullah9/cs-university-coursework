
---

### **Use Case 1: Browse Menu**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to browse the restaurant’s menu.

**Precondition:**  
The customer is seated at the table with the system in customer mode.

**Postcondition:**  
The customer can view all menu items, including descriptions, prices, and ratings.

**Trigger:**  
The customer interacts with the tablet and selects the "Menu" option.

---

**Basic Flow:**
1. The customer selects the “Menu” option on the tablet.
2. The system displays categories of food items (e.g., Appetizers, Main Course, Drinks, Desserts).
3. The customer selects a category to view specific items.
4. The system shows the item’s name, description, ingredients, price, picture, and ratings for each item in that category.
5. The customer can navigate between categories and view additional details by selecting any item.

---

**Alternate Flows:**
1. **A1:** If the customer does not find the desired item in the selected category, they can switch to another category.
   - The system displays the items in the newly selected category.
---

**Exceptions:**
1. **E1:** **Menu Unavailable Due to System Updates:**
   - If the menu is temporarily unavailable due to updates, the system displays a message: “Menu is currently being updated. Please try again later.”
   - The customer can try again after a few moments.
2. **E2:** **Out-of-Stock Items:**
   - If an item is unavailable or out of stock, the system grays out the item and displays a message: “This item is currently unavailable.”
   - The customer can choose another item or continue browsing the menu.

---

### **Use Case 2: Add Items to Cart**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to select menu items and add them to their cart.

**Precondition:**  
The customer has browsed the menu and selected an item.

**Postcondition:**  
The selected item is added to the customer’s cart with any customization or quantity specified.

**Trigger:**  
The customer selects a menu item and chooses to add it to their cart.

---

**Basic Flow:**
1. The customer selects a menu item from the displayed list.
2. The system displays a screen with options for customization (e.g., add toppings, remove ingredients).
3. The customer selects the desired quantity and customizations for the item.
4. The customer clicks the “Add to Cart” button.
5. The system updates the cart with the selected item and displays a confirmation.

---

**Alternate Flows:**
1. **A1:** **Customizing the Item:**
   - If the item has customizable options (e.g., extra cheese, choice of sides), the system prompts the customer to select customization before adding it to the cart.
   - The customer selects customizations, and the system updates the cart accordingly.
2. **A2:** **Changing Quantity Before Adding to Cart:**
   - If the customer wants more than one of the same item, they select the quantity before adding it to the cart.
   - The system reflects the updated quantity and adds the correct number of items to the cart.

---

**Exceptions:**
1. **E1:** **Out-of-Stock Items:**
   - If the item is out of stock when the customer attempts to add it to the cart, the system displays an error message: “This item is out of stock.”
   - The customer can select an alternative item or modify the order.
2. **E2:** **System Error When Adding to Cart:**
   - If there is a system issue while adding the item, the system displays: “Unable to add item to the cart. Please try again.”
   - The customer can retry or select another item.

---

### **Use Case 3: View Cart**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to view and review the items they have added to their cart.

**Precondition:**  
The customer has added at least one item to their cart.

**Postcondition:**  
The customer can see a summary of all items in their cart, including item names, quantities, prices, and any customizations.

**Trigger:**  
The customer selects the "View Cart" option after adding items.

---

**Basic Flow:**
1. The customer selects the “View Cart” option.
2. The system displays a list of all items in the cart with details such as name, price, quantity, and any customizations.
3. The system displays the total price of the order, including any discounts or promotions applied.
4. The customer reviews the items in the cart before proceeding to checkout.

---

**Alternate Flows:**
1. **A1:** **Updating Quantities:**
   - The customer can select any item in the cart to update its quantity.
   - The system recalculates the total price and updates the cart accordingly.
2. **A2:** **Removing Items from the Cart:**
   - The customer can remove an item from the cart.
   - The system removes the item and updates the cart and total price.

---

**Exceptions:**
1. **E1:** **Cart Item Stock Error:**
   - If an item in the cart is found to be out of stock before checkout, the system flags it with an error: “Item out of stock.”
   - The customer can remove the item or choose an alternative.
2. **E2:** **System Error While Viewing Cart:**
   - If the system fails to load the cart, an error message is displayed: “Unable to retrieve cart details. Please try again.”

---

### **Use Case 4: Place Order**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to finalize their order and submit it to the restaurant for preparation.

**Precondition:**  
The customer has reviewed their cart and wishes to place the order.

**Postcondition:**  
The order is confirmed and sent to the counter and kitchen.

**Trigger:**  
The customer selects the "Place Order" option after reviewing the cart.

---

**Basic Flow:**
1. The customer selects the “Place Order” button after reviewing the cart.
2. The system confirms the items in the cart and calculates the total price.
3. The customer confirms the order and chooses to proceed with payment.
4. The system processes the order and sends it to the counter and kitchen for preparation.
5. The system displays an order confirmation and the estimated preparation time.

<!-- --- -->

<!-- **Alternate Flows:**
1. **A1:** **Applying a Discount or Promo Code:**
   - If the customer has a discount or promo code, they can apply it before placing the order.
   - The system recalculates the total price with the discount applied. -->

---

**Exceptions:**
1. **E1:** **Payment Failure:**
   - If the payment fails after the order is confirmed, the system displays an error message: “Payment could not be processed. Please try again.”
   - The customer can retry the payment process or select a different payment method.
2. **E2:** **Out-of-Stock Items During Order Confirmation:**
   - If an item becomes unavailable during the final confirmation, the system displays: “One or more items in your cart are unavailable.”
   - The customer can adjust their order and retry.

---

### **Use Case 5: Make Payment**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to pay for their order.

**Precondition:**  
The customer has placed an order and is ready to complete the payment.

**Postcondition:**  
The payment is processed, and the order is confirmed as paid.

**Trigger:**  
The customer selects the payment method after placing the order.

---

**Basic Flow:**
1. The system displays the total bill, including any discounts or taxes.
2. The customer selects their preferred payment method (e.g., credit card, mobile wallet).
3. The customer enters the necessary payment details.
4. The system processes the payment.
5. The system confirms successful payment and updates the order status to "Paid."

---

**Alternate Flows:**
1. **A1:** **Using a Different Payment Method:**
   - If the customer’s preferred payment method fails or is unavailable, they can select an alternate method.
   - The system retries the payment with the new method.

---

**Exceptions:**
1. **E1:** **Payment Gateway Error:**
   - If there is an issue with the payment gateway, the system displays: “Payment could not be processed. Please try again later.”
   - The customer can either retry immediately or come back later to complete the payment.
<!-- 2. **E2:** **Insufficient Funds:**
   - If the customer’s payment method has insufficient funds, the system displays: “Insufficient funds. Please select a different payment method.” -->

---

### **Use Case 6: View Order Status**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to track the status of their order.

**Precondition:**  
The customer has placed an order.

**Postcondition:**  
The customer can view the order status as it progresses from preparation to delivery.

**Trigger:**  
The customer selects the “View Order Status” option.

---

**Basic Flow:**
1. The customer selects “View Order Status.”
2. The system displays the current status of the order (e.g., “Received,” “In Preparation,” “Ready for Pickup”).

3. The customer can refresh the status at any time to get the latest updates on their order.
4. The system notifies the customer when their order is ready for pickup or delivery, depending on the service.

---

**Alternate Flows:**
1. **A1:** **Order Delay Notification:**
   - If the order is taking longer than expected, the system sends a notification: “Your order is delayed. We apologize for the inconvenience.”
   - The customer can choose to wait or cancel the order if they no longer wish to proceed.
2. **A2:** **Order Completed Notification:**
   - Once the order is completed and ready, the system notifies the customer: “Your order is ready for pickup/delivery.”
   - The customer can then proceed to collect their order or prepare for delivery.

---

**Exceptions:**
1. **E1:** **Order Status Retrieval Error:**
   - If the system fails to retrieve the order status, it displays: “Unable to retrieve order status. Please try again.”
   - The customer can retry after a brief moment or contact support for assistance.
2. **E2:** **Order Not Found:**
   - If the system cannot locate the order, it displays: “No order found. Please check your order details.”
   - The customer can verify their order ID and attempt again.

---
<!-- 
### **Use Case 7: Cancel Order**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to cancel their order if needed.

**Precondition:**  
The customer has placed an order that is still in preparation and has not yet been completed.

**Postcondition:**  
The order is canceled, and the customer receives confirmation of the cancellation.

**Trigger:**  
The customer selects the “Cancel Order” option.

---

**Basic Flow:**
1. The customer selects the “Cancel Order” button.
2. The system checks the current status of the order.
3. If the order is eligible for cancellation (not yet prepared or delivered), the system proceeds with the cancellation.
4. The system confirms the cancellation and updates the order status to “Canceled.”
5. The customer receives a confirmation message regarding the cancellation.

---

**Alternate Flows:**
1. **A1:** **Cancellation Confirmation:**
   - Before finalizing the cancellation, the system prompts: “Are you sure you want to cancel your order?”
   - The customer confirms to proceed or cancels the cancellation action.
2. **A2:** **Order Already Prepared:**
   - If the order has already been prepared, the system displays: “Order cannot be canceled as it is already being prepared.”
   - The customer can choose to proceed with pickup or wait for delivery.

---

**Exceptions:**
1. **E1:** **Cancellation Error:**
   - If there is an issue processing the cancellation, the system displays: “Unable to cancel your order. Please try again later.”
   - The customer can attempt to cancel again or contact support for assistance.
2. **E2:** **Order Not Found for Cancellation:**
   - If the order ID is invalid or not found, the system displays: “No order found for cancellation.”
   - The customer can check their order details and try again. -->

---

### **Use Case 8: Provide rating**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to provide rating on their dining experience.

**Precondition:**  
The customer has completed their order and received their food.

**Postcondition:**  
The rating is submitted and stored for restaurant review.

**Trigger:**  
Before the customer is leaving The system will ask for rating on Products.

---

**Basic Flow:**
1. The system prompts the customer to rate their experience (1 to 5 stars).
2. The customer submits the rating.
3. The system confirms receipt of the rating and thanks the customer.

---

**Alternate Flows:**
1. **A1:** **Editing rating:**
   - Before submission, the customer can review and edit their rating.
   - The system allows the customer to make changes and resubmit.
2. **A2:** **Skipping Feedback:**
   - The customer can choose to skip providing feedback if they prefer not to share their experience.
   - The system returns to the main menu without submitting any feedback.

---

**Exceptions:**
1. **E1:** **RAting Submission Error:**
   - If there is a system error during Rating submission, the system displays: “Unable to submit Rating. Please try again later.”
   - The customer can retry submitting the Rating later.

---

### **Use Case 8: Call Waiter**

**Primary Actor:**  
Customer

**Goal:**  
To enable the customer to request assistance from a waiter.

**Precondition:**  
The customer requires assistance and is using the tablet.

**Postcondition:**  
A notification is sent to the staff indicating that the customer requires assistance.

**Trigger:**  
The customer selects the “Call Waiter” button on the tablet.

---

**Basic Flow:**
1. The customer selects the “Call Waiter” button.
2. The system displays a confirmation message: “Waiter has been notified.”
3. The system sends a notification to the restaurant staff.
4. A waiter responds to the request.

---

**Alternate Flows:**
1. **A1:** **Cancel Call Request:**
   - If the customer no longer needs assistance, they can cancel the request before the waiter arrives.
   - The system displays a cancellation confirmation and removes the waiter notification.

---

**Exceptions:**
1. **E1:** **Notification System Error:**
   - If the notification fails to send, the system displays: “Unable to notify staff. Please try again.”
   - The customer can attempt to call the waiter again.
2. **E2:** **No Waiter Available:**
   - If no waiters are available to respond, the system displays: “All staff are currently occupied. Please wait.”
   - The customer can choose to retry later.

---

<!-- ### **Use Case 9: View Special Offers**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to view any special offers or discounts currently available.

**Precondition:**  
The customer is using the system in customer mode.

**Postcondition:**  
The customer can see the list of active special offers and discounts.

**Trigger:**  
The customer selects the “Special Offers” option.

---

**Basic Flow:**
1. The customer selects the “Special Offers” option.
2. The system displays a list of current promotions, including discounts and offers.
3. The customer can click on each offer for more details (e.g., validity period, applicable items).
4. The system allows the customer to apply applicable discounts while ordering.

---

**Alternate Flows:**
1. **A1:** **Expired Offers:**
   - If an offer has expired, it is marked as such, and the system provides a message: “This offer is no longer valid.”
   - The customer can choose to view other current offers.

---

**Exceptions:**
1. **E1:** **System Error Retrieving Offers:**
   - If there is an issue retrieving offers, the system displays: “Unable to fetch special offers. Please try again later.”
   - The customer can check back later.
2. **E2:** **No Offers Available:**
   - If there are currently no special offers, the system displays: “No special offers available at this time.” -->

---
<!-- 
### **Use Case 10: View Top-Rated Items**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to view items on the menu that have received the highest ratings.

**Precondition:**  
The customer is using the system in customer mode.

**Postcondition:**  
The customer can see a list of top-rated menu items.

**Trigger:**  
The customer selects the “Top-Rated Items” option.

---

**Basic Flow:**
1. The customer selects the “Top-Rated Items” option.
2. The system retrieves and displays a list of items with the highest ratings.
3. The customer can click on any item to view more details, including descriptions, ingredients, and prices.

---

**Alternate Flows:**
1. **A1:** **Sort by Rating:**
   - The customer can sort the top-rated items by different criteria (e.g., rating, price).
   - The system updates the displayed list based on the selected criteria.

---

**Exceptions:**
1. **E1:** **No Top-Rated Items Available:**
   - If there are no items with ratings, the system displays: “No top-rated items available.”
   - The customer can return to the main menu.
2. **E2:** **System Error Retrieving Ratings:**
   - If there is a problem retrieving ratings, the system displays: “Unable to fetch ratings at this time.”
   - The customer can try again later.

---

### **Use Case 11: View Trending Items**

**Primary Actor:**  
Customer

**Goal:**  
To allow the customer to view items that are currently trending in the restaurant.

**Precondition:**  
The customer is using the system in customer mode.

**Postcondition:**  
The customer can see a list of trending menu items.

**Trigger:**  
The customer selects the “Trending Items” option.

---

**Basic Flow:**
1. The customer selects the “Trending Items” option.
2. The system retrieves and displays a list of items currently trending based on sales or popularity.
3. The customer can click on any item for more details.

---

**Alternate Flows:**
1. **A1:** **Sort by Trending Criteria:**
   - The customer can sort trending items based on different factors (e.g., most sold, highest rated).
   - The system updates the display according to the selected sorting option.

---

**Exceptions:**
1. **E1:** **No Trending Items Available:**
   - If there are no trending items, the system displays: “No trending items available at this time.”
   - The customer can navigate back to the menu.
2. **E2:** **System Error Retrieving Trending Items:**
   - If there is an issue retrieving trending items, the system displays: “Unable to fetch trending items. Please try again later.”
   - The customer can attempt to retrieve the information again later.

---

### **Use Case 12: Update System (Admin)**

**Primary Actor:**  
Admin

**Goal:**  
To allow the admin to update the system settings, including the menu, offers, and features.

**Precondition:**  
The admin is logged into the system.

**Postcondition:**  
The system reflects the updates made by the admin.

**Trigger:**  
The admin selects the “Update System” option.

---

**Basic Flow:**
1. The admin selects the “Update System” option.
2. The system displays options for updating the menu, offers, and features.
3. The admin selects the desired update option.
4. The admin makes the necessary changes and submits the update.
5. The system confirms the updates and reflects them in real-time.

---

**Alternate Flows:**
1. **A1:** **Undo Changes:**
   - If the admin decides to revert changes before final submission, they can select the “Undo” option.
   - The system restores previous settings.

---

**Exceptions:**
1. **E1:** **Update Error:**
   - If an error occurs during the update process, the system displays: “Unable to complete the update. Please try again.”
   - The admin can retry or check for specific error messages.
2. **E2:** **Unauthorized Update Attempt:**
   - If a non-admin user attempts to access the update system, the system displays: “Access denied. Only admins can perform this action.”
   - The user is returned to the main menu. -->

---

### **Use Case 13: Manage Manager Accounts (Admin)**

**Primary Actor:**  
Admin

**Goal:**  
To allow the admin to manage manager accounts.

**Precondition:**  
The admin is logged into the system.

**Postcondition:**  
The manager accounts are updated based on the admin's actions.

**Trigger:**  
The admin selects the “Manage Manager Accounts” option.

---

**Basic Flow:**
1. The admin selects the “Manage Manager Accounts” option.
2. The system displays a list of all current manager accounts.
3. The admin can add new managers, remove existing managers, or update manager information.
4. The admin submits changes.
5. The system confirms the changes and updates the manager accounts accordingly.

---

**Alternate Flows:**
1. **A1:** **Cancel Changes:**
   - The admin can choose to cancel the changes before submission.
   - The system does not apply any changes.

---

**Exceptions:**
1. **E1

:** **Account Not Found:**
   - If a manager account the admin attempts to update or remove does not exist, the system displays: “Manager account not found.”
   - The admin can retry the operation.
2. **E2:** **System Error During Account Management:**
   - If there is an issue during the management process, the system displays: “Unable to manage accounts. Please try again later.”
   - The admin can attempt the action again later.

---

### **Use Case 14: Manage Table IDs (Admin)**

**Primary Actor:**  
Admin

**Goal:**  
To allow the admin to manage table IDs in the restaurant.

**Precondition:**  
The admin is logged into the system.

**Postcondition:**  
The table IDs are updated based on the admin's actions.

**Trigger:**  
The admin selects the “Manage Table IDs” option.

---

**Basic Flow:**
1. The admin selects the “Manage Table IDs” option.
2. The system displays a list of current table IDs.
3. The admin can add, remove, or update table IDs.
4. The admin submits the changes.
5. The system confirms the updates and reflects them in real-time.

---

**Alternate Flows:**
1. **A1:** **Undo Changes:**
   - The admin can opt to undo any changes made before submission.
   - The system reverts to the previous table ID settings.

---

**Exceptions:**
1. **E1:** **Table ID Not Found:**
   - If a specified table ID does not exist, the system displays: “Table ID not found.”
   - The admin can retry or check the list of available IDs.
2. **E2:** **System Error During Table Management:**
   - If there is an issue managing table IDs, the system displays: “Unable to manage table IDs. Please try again later.”
   - The admin can try the operation again.

---

### **Use Case 15: Manage Branches (Admin)**

**Primary Actor:**  
Admin

**Goal:**  
To allow the admin to manage restaurant branches.

**Precondition:**  
The admin is logged into the system.

**Postcondition:**  
The branches are updated based on the admin's actions.

**Trigger:**  
The admin selects the “Manage Branches” option.

---

**Basic Flow:**
1. The admin selects the “Manage Branches” option.
2. The system displays a list of all branches.
3. The admin can add new branches, remove existing branches, or update branch information.
4. The admin submits the changes.
5. The system confirms the updates and reflects them in real-time.

---

**Alternate Flows:**
1. **A1:** **Cancel Changes:**
   - The admin can choose to cancel any changes made before submission.
   - The system does not apply the changes.

---

**Exceptions:**
1. **E1:** **Branch Not Found:**
   - If the admin attempts to update or remove a non-existent branch, the system displays: “Branch not found.”
   - The admin can retry with the correct branch information.
2. **E2:** **System Error During Branch Management:**
   - If there is a system error during branch management, the system displays: “Unable to manage branches. Please try again later.”
   - The admin can attempt the operation again later.

---

### **Use Case 16: Update Menu Items (Admin)**

**Primary Actor:**  
Admin

**Goal:**  
To allow the admin to update menu items, including adding, removing, or modifying existing items.

**Precondition:**  
The admin is logged into the system.

**Postcondition:**  
The menu items are updated according to the admin's actions.

**Trigger:**  
The admin selects the “Update Menu Items” option.

---

**Basic Flow:**
1. The admin selects the “Update Menu Items” option.
2. The system displays a list of all current menu items.
3. The admin can add new items, remove existing items, or modify details of current items.
4. The admin submits the changes.
5. The system confirms the updates and reflects them in the menu.

---

**Alternate Flows:**
1. **A1:** **Cancel Changes:**
   - The admin can choose to cancel any changes made before submission.
   - The system does not apply the changes.

---

**Exceptions:**
1. **E1:** **Item Not Found:**
   - If an item the admin attempts to update or remove does not exist, the system displays: “Menu item not found.”
   - The admin can retry the operation.
2. **E2:** **System Error During Menu Management:**
   - If there is an issue during the menu management process, the system displays: “Unable to update menu items. Please try again later.”
   - The admin can attempt the action again later.

---

### **Use Case 17: Remove Menu Items (Admin)**

**Primary Actor:**  
Admin

**Goal:**  
To allow the admin to remove items from the menu.

**Precondition:**  
The admin is logged into the system.

**Postcondition:**  
The selected menu items are removed from the system.

**Trigger:**  
The admin selects the “Remove Menu Items” option.

---

**Basic Flow:**
1. The admin selects the “Remove Menu Items” option.
2. The system displays a list of current menu items.
3. The admin selects the items to be removed.
4. The admin confirms the removal.
5. The system updates the menu and confirms that the items have been removed.

---

**Alternate Flows:**
1. **A1:** **Cancel Removal:**
   - The admin can cancel the removal process before final confirmation.
   - The system does not apply any changes.

---

**Exceptions:**
1. **E1:** **Item Not Found:**
   - If an item the admin attempts to remove does not exist, the system displays: “Menu item not found.”
   - The admin can retry the operation.
2. **E2:** **System Error During Item Removal:**
   - If there is an issue during the removal process, the system displays: “Unable to remove menu items. Please try again later.”
   - The admin can attempt the action again later.

---

### **Use Case 18: Update Special Offers (Admin)**

**Primary Actor:**  
Admin

**Goal:**  
To allow the admin to create and modify special offers, such as discounts and promotions.

**Precondition:**  
The admin is logged into the system.

**Postcondition:**  
The special offers are updated or created as per the admin's input.

**Trigger:**  
The admin selects the “Update Special Offers” option.

---

**Basic Flow:**
1. The admin selects the “Update Special Offers” option.
2. The system displays a list of current special offers.
3. The admin can add new offers, modify existing offers, or remove offers.
4. The admin submits the changes.
5. The system confirms the updates and reflects the special offers.

---

**Alternate Flows:**
1. **A1:** **Cancel Changes:**
   - The admin can choose to cancel any changes made before submission.
   - The system does not apply the changes.

---

**Exceptions:**
1. **E1:** **Offer Not Found:**
   - If an offer the admin attempts to modify or remove does not exist, the system displays: “Offer not found.”
   - The admin can retry the operation.
2. **E2:** **System Error During Offer Management:**
   - If there is an issue during the management of special offers, the system displays: “Unable to manage special offers. Please try again later.”
   - The admin can attempt the operation again later.

---

### **Use Case 19: Toggle System Mode (Admin)**

**Primary Actor:**  
Admin

**Goal:**  
To allow the admin to switch between light mode and dark mode for the system interface.

**Precondition:**  
The admin is logged into the system.

**Postcondition:**  
The system interface mode is updated according to the admin's selection.

**Trigger:**  
The admin selects the “Toggle System Mode” option.

---

**Basic Flow:**
1. The admin selects the “Toggle System Mode” option.
2. The system displays the current mode (light/dark).
3. The admin selects the desired mode (light or dark).
4. The system updates the interface to the selected mode.
5. The system confirms that the mode has been changed.

---

**Alternate Flows:**
1. **A1:** **Cancel Mode Change:**
   - The admin can opt not to change the mode before confirming.
   - The system retains the current mode.

---

**Exceptions:**
1. **E1:** **System Error Changing Mode:**
   - If there is an issue changing the mode, the system displays: “Unable to change system mode. Please try again later.”
   - The admin can attempt to change the mode again later.

---

---------------------------------------------------
---

### **Use Case 1: View Order Status**

- **Use Case Name:** View Order Status  
- **Actor:** Manager  
- **Triggers:** The Manager clicks the "View Order Status" button.
- **Precondition:** The Manager is logged into the system.  
- **Postcondition:** The Manager can see the status of all customer orders.  

#### **Main Flow:**
1. The Manager selects the "View Order Status" option from the menu.
2. The system retrieves the current status of all orders.
3. The Manager views the order status, including preparation stages and estimated delivery times.

#### **Alternate Flow:**
- **No Orders Available:**  
  - If there are no orders, the system displays a message indicating no orders are available.

#### **Exceptions:**
- **System Error:** If the system fails to retrieve order information, an error message is displayed, and the Manager is prompted to try again.

---

### **Use Case 2: Toggle Modes (Customer/Manager)**

- **Use Case Name:** Toggle Modes  
- **Actor:** Manager 
- **Triggers:**  The Manager clicks the "Toggle Mode" button.
- **Precondition:** The Manager is logged into the system.  
- **Postcondition:** The tablet is set to the selected mode.  
#### **Main Flow:**
1. The Manager selects the "Toggle Mode" option.
2. The system prompts the Manager to choose between "Customer Mode" or "Manager Mode."
3. The Manager selects the desired mode.
4. The system switches the interface to the selected mode.

#### **Alternate Flow:**
- **Cancelled Operation:**  
  - If the Manager cancels the operation, the system remains in the current mode.

#### **Exceptions:**
- **Invalid Selection:** If the Manager selects an invalid option, an error message is displayed, prompting them to make a valid choice.

---

### **Use Case 3: View Table Status**
- **Use Case Name:** View Table Status  
- **Actor:** Manager  
- **Triggers:** The Manager clicks the "View Table Status" button.
- **Precondition:** The Manager is logged into the system.  
- **Postcondition:** The Manager can see the status of all tables in the restaurant.  

#### **Main Flow:**
1. The Manager selects the "View Table Status" option from the menu.
2. The system retrieves the current status of all tables.
3. The Manager views the status (occupied, available, reserved) for each table.

#### **Alternate Flow:**
- **No Tables Available:**  
  - If there are no tables in the restaurant, the system displays a message indicating no tables are available.

#### **Exceptions:**
- **System Error:** If the system fails to retrieve table status, an error message is displayed, and the Manager is prompted to try again.

---

<!-- ### **Use Case 4: Manage Table IDs**

- **Use Case Name:** Manage Table IDs  
- **Actor:** Manager  
- **Precondition:** The Manager is logged into the system.  
- **Postcondition:** Table IDs are updated in the system as per Manager's actions.  

#### **Main Flow:**
1. The Manager selects the "Manage Table IDs" option.
2. The system displays the current list of table IDs.
3. The Manager chooses to add, remove, or modify a table ID.
4. The system updates the table ID list accordingly.

#### **Alternate Flow:**
- **Duplicate ID Error:**  
  - If the Manager tries to add a duplicate ID, the system prompts an error message.

#### **Triggers:**
- The Manager clicks the "Manage Table IDs" button.

#### **Exceptions:**
- **Invalid Input:** If the Manager enters an invalid table ID, an error message is displayed. -->

---

### **Use Case 5: View Customer Orders**

- **Use Case ID:** UC-005  
- **Use Case Name:** View Customer Orders  
- **Actor:** Manager  
- **Triggers:** The Manager clicks the "View Customer Orders" button.
- **Precondition:** The Manager is logged into the system.  
- **Postcondition:** The Manager can see all customer orders and details.  

#### **Main Flow:**
1. The Manager selects the "View Customer Orders" option from the menu.
2. The system retrieves and displays all customer orders, including details (item names, quantities, total price, etc.).
3. The Manager reviews the order details.

#### **Alternate Flow:**
- **No Orders Found:**  
  - If there are no orders placed by customers, the system displays a message indicating no orders are found.

#### **Exceptions:**
- **System Error:** If the system fails to retrieve customer orders, an error message is displayed, and the Manager is prompted to try again.

---

### **Use Case 6: Verify Customer Payment**

- **Use Case Name:** Verify Customer Payment  
- **Actor:** Manager  
- **Triggers:** The Manager clicks the "Verify Customer Payment" button.
- **Precondition:** The Manager is logged into the system.  
- **Postcondition:** The Manager knows whether the customer has made a payment.  

#### **Main Flow:**
1. The Manager selects the "Verify Customer Payment" option.
2. The system retrieves payment status for the selected order.
3. The Manager views the payment status (paid/unpaid).

#### **Alternate Flow:**
- **Order Not Found:**  
  - If the selected order is not found, the system displays a message indicating the order does not exist.

#### **Exceptions:**
- **System Error:** If the system fails to retrieve payment status, an error message is displayed.

---

### **Use Case 7: View Customer Feedback**

- **Use Case Name:** View Customer Feedback  
- **Actor:** Manager  
- **Triggers:** The Manager clicks the "View Customer Feedback" button.
- **Precondition:** The Manager is logged into the system.  
- **Postcondition:** The Manager can view feedback provided by customers.  

#### **Main Flow:**
1. The Manager selects the "View Customer Feedback" option.
2. The system retrieves all feedback entries.
3. The Manager views the feedback details.

#### **Alternate Flow:**
- **No Feedback Available:**  
  - If there is no feedback from customers, the system displays a message indicating no feedback is available.

#### **Exceptions:**
- **System Error:** If the system fails to retrieve feedback entries, an error message is displayed.

---

### **Use Case 8: Assign Waiter to Customer**

- **Use Case Name:** Assign Waiter to Customer  
- **Actor:** Manager  
- **Triggers:** The Manager clicks the "Assign Waiter" button.
- **Precondition:** The Manager is logged into the system.  
- **Postcondition:** A waiter is assigned to assist the customer.  

#### **Main Flow:**
1. The Manager views a list of customers who have called for a waiter.
2. The Manager selects a customer from the list.
3. The system displays available waiters.
4. The Manager assigns a waiter to the customer.

#### **Alternate Flow:**
- **No Waiters Available:**  
  - If no waiters are available, the system displays a message indicating that no waiters are currently free.

#### **Exceptions:**
- **Assignment Error:** If there’s an error assigning the waiter, an error message is displayed.

---
new
### **Use Case 9: Manage Stock Availability**


- **Use Case Name:** Manage Stock Availability  
- **Actor:** Manager  
-  **Triggers:** The Manager clicks the "Manage Stock Availability" button.
- **Precondition:** The Manager is logged into the system.  
- **Postcondition:** Items are marked as out of stock if they are unavailable.  

#### **Main Flow:**
1. The Manager selects the "Manage Stock Availability" option.
2. The system displays the list of menu items with their current stock status.
3. The Manager selects items to mark as out of stock.
4. The system updates the stock status for the selected items.

#### **Alternate Flow:**
- **Invalid Item Selection:**  
  - If the Manager tries to mark an item that is already out of stock, the system prompts an error message.
#### **Exceptions:**
- **System Error:** If the system fails to update the stock status, an error message is displayed.
