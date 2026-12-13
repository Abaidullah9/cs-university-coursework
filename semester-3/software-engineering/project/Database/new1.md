## Use Cases

### Use Case 1: Sign In

#### Primary Actors
- Admin
- Manager

#### Goal
To allow the admin, manager, or customer to sign in to the system.

#### Precondition
The user has a valid account and is on the sign-in page.

#### Postcondition
The user is authenticated and granted access to the system based on their role.

#### Trigger
The user enters their credentials and clicks the sign-in button.

#### Basic Flow
- The system displays the sign-in page with option to select the role (admin, manager, or customer).
- The user selects the role (admin, manager, or customer).
- The user enters their username and password.
- If the user selects the customer role, the system asks for the table ID.
- The user clicks the sign-in button.
- If the user is an admin, the system validates the credentials and grants access to the admin interface.
- If the user is a manager, the system validates the credentials and grants access to the manager interface.
- If the user is a customer, the system validates the credentials and grants access to the customer interface.

#### Alternative Flow
- If the user clicks "Learn more" link, the system displays additional information about the sign-in process.
#### Quality Requirements:
- The sign-in process should be intuitive and easy to navigate for all roles (admin, manager, customer).
- The system should authenticate users quickly and securely, handling multiple sign-ins without delays.
- Error messages for incorrect credentials should be clear and actionable.
- Role-based access should ensure that the correct interface is loaded based on the user's role.
- The user interface must be responsive across different devices and screen sizes.

#### Exception Flow
- If the user enters invalid credentials, the system displays an error message and prompts the user to try again.

### Use Case 2: Sign Out

#### Primary Actors
- Admin
- Manager
- Customer

#### Goal
To allow the admin, manager, or customer to sign out of the system.

#### Precondition
The user is logged in to the system and is on the settings page.

#### Postcondition
The user is logged out of the system and redirected to the sign-in page.

#### Trigger
The user clicks the sign-out button.

#### Basic Flow
- The system displays the settings page with the sign-out button.
- The user clicks the sign-out button.
- If the user is a customer, the system asks for manager's password to confirm sign out.
- The user enters the manager's password.
- The system logs out the user and redirects to the sign-in page.

#### Alternative Flow
- If the user is an admin or manager, the system logs out the user and redirects to the sign-in page.
#### Quality Requirements:

- The sign-out process should be simple and require minimal steps.
- The system must ensure proper security, especially for customer sign-outs requiring manager confirmation.
- The process should log out users without any delay and redirect to the sign-in page instantly.
- Error messages should be displayed if the manager’s password for customer log-out is incorrect.
- The system must handle multiple sign-out requests without conflicts.

#### Exception Flow
- If the user cancels the sign-out process, the system remains on the settings page.
- If the user enters an incorrect password, the system displays an error message and prompts the user to try again.

### Use Case 3: Browse Menu

#### Primary Actor
Customer

#### Goal
To allow the customer to browse the restaurant's menu.

#### Precondition
The customer is seated at the table with the system in customer mode.

#### Postcondition
The customer can view the menu items and select items to view details.

#### Trigger
The customer selects one of the main menu categories.

#### Basic Flow
- The system displays the main menu categories.
- The customer selects a category to view subcategories.
- The customer can scroll through the list and view details of each item.
- The customer can select an item to view its description, price, and rating.

#### Alternative Flow
- If the customer needs assistance, they can call for help using the system.
#### Quality Requirements:

- The menu browsing experience should be smooth, with fast loading times for categories and item details.
- The interface should be user-friendly and optimized for readability and accessibility.
- Customers should be able to easily navigate between categories and view item details without confusion.
- The system should promptly inform the customer if an item is out of stock.
- The system should handle concurrent menu browsing requests efficiently.

#### Exception Flow
- If an item is out of stock, the system displays a notification to inform the customer.
- Customers can call for help if they have any issues with the menu.

### Use Case 4: Browse Deals and Promotions

#### Primary Actor
Customer

#### Goal
To allow the customer to view available deals and promotions.

#### Precondition
The customer is seated at the table with the system in customer mode.

#### Postcondition
The customer can view details of available deals and promotions.

#### Trigger
The customer clicks on the "Home" button from the navigation pane.

#### Basic Flow
- The system displays the home page with a carousel of deals and promotions.
- The customer can scroll through the carousel to view different deals.
- The customer can click on a deal to view more details and check out.
- The customer can view top trending and top-rated items on the home page.
- The customer can click on "Discover More" to navigate to specific category pages.
- The customer can add items to the cart directly from the home page.

#### Alternative Flow
- The customer can call for help if they have any issues with the deals or promotions.
#### Quality Requirements:

- Deals and promotions should be prominently displayed, easy to navigate, and visually appealing.
- The system should allow fast browsing through deals without delays or loading issues.
- Promotional details must be clear, with easy access to more information or checkout options.
- The system should be capable of showing real-time promotions without any inconsistencies.
- Customers should be able to add promotional items to their cart without glitches.
#### Exception Flow
None

### Use Case 5: Add Item to Cart

#### Primary Actor
Customer

#### Goal
To allow the customer to add an item to the cart.

#### Precondition
The customer has selected an item from the menu.

#### Postcondition
The item is added to the cart.

#### Trigger
The customer selects the "+" button to open the add to cart dialog.

#### Basic Flow
- The system displays the add to cart dialog with item details.
- The customer selects the size and quantity of the item.
- The customer can choose toppings if available.
- The customer confirms the order by clicking the "Add to Cart" button.

#### Alternative Flow
- The customer can cancel the order by clicking the "Cancel" button.
#### Quality Requirements:

- The system should load the add-to-cart dialog quickly and display all necessary item details.
- The interface for selecting item size, quantity, and toppings should be intuitive and responsive.
- The system should prevent out-of-stock items from being added and provide clear notifications.
- Adding items to the cart should be reflected immediately, without lag or delay.
- Multiple customers adding items simultaneously should not result in data conflicts.
#### Exception Flow
- If the customer tries to add an item that is out of stock, the system displays an error message.
- Customers can call for help if they have any issues with their order.

### Use Case 6: Place Order

#### Primary Actor
Customer

#### Goal
To allow the customer to place an order.

#### Precondition
The customer has items in the cart.

#### Postcondition
The order is sent to the manager's interface for processing.

#### Trigger
The customer clicks the "Pay price" button to complete the order.

#### Basic Flow
- The system displays the cart with all selected items.
- The customer reviews the order and clicks the "Pay price" button.
- The system processes the payment and sends the order to the manager.
- The customer receives a confirmation by placing the order in "Orders" section.
- The customer can write a review for the ordered items.
- The customer can view the estimated time for the order to be ready.

#### Alternative Flow
- The customer can remove items from the cart before placing the order.
#### Quality Requirements:

- The system should process customer orders securely and quickly.
- The customer should receive clear feedback upon placing an order, including order confirmation and estimated wait time.
- Any errors in payment processing should be handled gracefully, with clear messaging.
- The system must handle multiple customers placing orders simultaneously without delays or conflicts.
- Customers should be able to easily edit or remove items before finalizing their order.

#### Exception Flow
- If there are no items in the cart, the system displays a message indicating no items to order.
- If the payment fails, the system displays an error message and prompts the customer to try again.
- Customers can call for help if they have any issues with their order.

### Use Case 7: View Order Status

#### Primary Actor
Customer

#### Goal
To allow the customer to view the status of their order.

#### Precondition
The customer has placed an order.

#### Postcondition
The customer can track the progress of their order.

#### Trigger
The customer clicks on the "Orders" section.

#### Basic Flow
- The system displays the list of current and past orders.
- The system shows the status of each order (e.g., estimated time, ready, completed).

#### Alternative Flow
None
#### Quality Requirements:

- The system should provide real-time updates on the status of customer orders.
- Order status should be displayed in a clear, easy-to-understand manner.
- The interface should be optimized for quick navigation and minimal delays when checking order status.
- The system should handle multiple users checking their order status at the same time.
#### Exception Flow
- If there are no current orders, the system displays a message indicating no orders in progress.
- Customers can call for help if they have any issues with their order.

### Use Case 8: Call for Help

#### Primary Actor
Customer

#### Goal
To allow the customer to call for help from the waitstaff.

#### Precondition
The customer needs assistance.

#### Postcondition
The waitstaff is notified of the customer's request for help.

#### Trigger
The customer clicks on the "Call for Help" button.

#### Basic Flow

- The system displays the call for help dialog.
- The customer waits for the waitstaff to respond.

#### Alternative Flow
None
#### Quality Requirements:

- The system should provide immediate feedback to the customer when help is requested.
- Notifications should reach the waitstaff quickly, ensuring a timely response.
- The customer interface should be simple and intuitive to avoid accidental or unclear requests for help.
- The system should handle multiple calls for help without confusion or delays.
#### Exception Flow
- If the waitstaff does not respond promptly, the customer can try calling again.
- If the issue is urgent, the customer can call the restaurant directly.
- If the customer's issue is resolved, they can cancel the call for help.

### Use Case 9: Provide Feedback

#### Primary Actor
Customer

#### Goal
To allow the customer to provide feedback on their dining experience.

#### Precondition
The manager has changed the order status to "Completed."

#### Postcondition
The feedback is submitted for review.

#### Trigger
The customer clicks on the "Write a Review" button.

#### Basic Flow
- The system displays the review dialog with option to rate the meal.
- The customer selects a star rating.

#### Alternative Flow
None
#### Quality Requirements:

- The feedback process should be simple and quick to complete, encouraging customers to provide input.
- The system should ensure that feedback is securely submitted and stored.
- Star ratings and text input should be easy to use and responsive.
- Feedback forms should be optimized for different device types and screen sizes.
#### Exception Flow
- The customer can cancel the review process if they change their mind.

### Use Case 10: Manage Orders

#### Primary Actor
Manager

#### Goal
To allow the manager to oversee and manage customer orders.

#### Precondition
The manager is logged in to the system.

#### Postcondition
The manager can track order status such as in-progress, ready, completed or, close the order.

#### Trigger
The manager clicks on the "Orders" section from the navigation pane.

#### Basic Flow
- The system displays the list of current orders.
- The manager can view the status of each order.
- The manager can change the status of an order (e.g., from in-progress to ready).
- The manager can close an order once it is completed.
- The manager can sort orders by status, time, or table number.
- The manager can search for specific orders by table number or order number.

#### Alternative Flow
None
#### Quality Requirements:

- The system should display orders in real-time, allowing the manager to track them without delays.
- Managers should be able to change the status of orders seamlessly, with immediate updates for customers.
- The system should support efficient filtering, sorting, and searching of orders.
- The system should handle multiple orders concurrently without causing data conflicts.

#### Exception Flow
None

### Use Case 11: Order History

#### Primary Actor
Manager

#### Goal
To allow the manager to view the history of customer orders.

#### Precondition
The manager is logged in to the system.

#### Postcondition
The manager can access past orders for reporting and analysis.

#### Trigger
The manager clicks on the "History" section from the navigation pane.

#### Basic Flow
- The system displays the list of past orders.
- The manager can view details of each order, including items, total price, and customer feedback.
- The manager can sort orders by date or table number.
- The manager can search for specific orders by table number, order number, or date.

#### Alternative Flow
None
#### Quality Requirements:

- The order history should be comprehensive, with all relevant details accessible to the manager.
- The system should allow managers to filter and search through past orders quickly and efficiently.
- Order history data should load quickly, even for large datasets.
- The system should be optimized to support reporting and analysis features without delays.

#### Exception Flow
- If there are no past orders, the system displays a message indicating no history available.

### Use Case 12: Manage Availability of Menu Items

#### Primary Actor
Manager

#### Goal
To allow the manager to monitor and update the availability of menu items.

#### Precondition
The manager is logged in to the system.

#### Postcondition
The manager can update the availability of menu items by marking them as in-stock or out-of-stock.

#### Trigger
The manager clicks on the "Menu" section from the navigation pane.

#### Basic Flow
- The system displays the list of menu items.
- The manager can view the availability status of each item.
- The manager can change the availability status of an item by marking it as in-stock or out-of-stock.
- The manager can sort items by category.
- The manager can search for specific items by name or category.

#### Alternative Flow
None
#### Quality Requirements:

- The system should allow the manager to update menu item availability instantly and without delays.
- The interface should make it easy to view and change the status of multiple items quickly.
- Availability updates should reflect immediately for customers viewing the menu.
- The system should prevent conflicts in availability data when accessed by multiple users.
#### Exception Flow
None

### Use Case 13: Manage Menu

#### Primary Actor
Admin

#### Goal
To allow the admin to manage the restaurant's menu.

#### Precondition
The admin is logged in to the system.

#### Postcondition
The admin can add, edit, or delete menu items.

#### Trigger
The admin clicks on the "Products" section from the navigation pane.

#### Basic Flow
- The system displays the list of menu items.
- The admin can add a new item to the menu.
- The admin can edit the details of an existing item.
- The admin can delete an item from the menu.
- The admin can sort items by category or price.
- The admin can search for specific items by name or category.

#### Alternative Flow
None
#### Quality Requirements:

- The system should allow the admin to manage the menu efficiently, with changes reflected in real-time.
- Menu modifications should be simple and quick, with clear error handling for invalid actions.
- The interface should support fast navigation, sorting, and searching of menu items.
- Data conflicts when multiple users are managing the menu simultaneously should be avoided.

#### Exception Flow
- If the admin tries to update or delete an item that is associated with an active order, the system displays a warning message.
- If the admin tries to delete an item that is part of a promotional deal, the system displays a warning message.
- If the admin tries to add an item that already exists in the menu, the system displays an error message.

### Use Case 14: Manage Promotional Deals

#### Primary Actor
Admin

#### Goal
To allow the admin to manage promotional deals and discounts.

#### Precondition
The admin is logged in to the system.

#### Postcondition
The admin can create, edit, or delete promotional deals.

#### Trigger
The admin clicks on the "Deals" section from the navigation pane.

#### Basic Flow
- The system displays the list of current deals and promotions.
- The admin can create a new deal by specifying the details.
- The admin can edit the details of an existing deal.
- The admin can delete a deal from the list.
- The admin can sort deals by category or discount percentage.
- The admin can search for specific deals by name or category.

#### Alternative Flow
None
#### Quality Requirements:

- The system should allow admins to create, edit, or delete promotional deals with ease.
- Promotions should be instantly reflected in the customer interface once they are added or updated.
- The system should handle concurrent management of deals by multiple users without errors.
- Deals associated with active orders should be protected from deletion, and clear warnings should be provided.
#### Exception Flow
- If the admin tries to delete a deal that is associated with an active order, the system displays a warning message.
- If the admin tries to create a deal with the same name as an existing deal, the system displays an error message.

### Use Case 15: Manage User Accounts

#### Primary Actor
Admin

#### Goal
To allow the admin to manage user accounts.

#### Precondition
The admin is logged in to the system.

#### Postcondition
The admin can add, edit, or delete user accounts.

#### Trigger
The admin clicks on the "Accounts" section from the navigation pane.

#### Basic Flow
- The system displays the list of user accounts (admins, managers).
- The admin can add a new user account by specifying the details such as name, role, and password.
- If the admin is adding a manager, the system asks for the branch assignment.
- The admin can edit the details of an existing user account.
- The admin can delete a user account from the list.
- The admin can sort accounts by role or name.
- The admin can search for specific accounts by name or role.

#### Alternative Flow
None
#### Quality Requirements:

- The system should allow user account management with minimal steps, ensuring quick user onboarding.
- Account details should be securely managed, and role-based access should be enforced at all levels.
- The system should handle multiple concurrent user account updates without conflicts.
- Clear feedback should be provided when creating or updating accounts, especially in case of errors.

#### Exception Flow
- If the admin tries to delete an account that is associated with an branch, the system displays a warning message.
- If the admin tries to create an account with the same username as an existing account, the system displays an error message.

### Use Case 16: Manage Branches

#### Primary Actor
Admin

#### Goal
To allow the admin to manage multiple restaurant branches.

#### Precondition
The admin is logged in to the system.

#### Postcondition
The admin can add, edit, or delete branch information.

#### Trigger
The admin clicks on the "Branches" section from the navigation pane.

#### Basic Flow
- The system displays the list of branches.
- The admin can add a new branch by specifying the details such as branch name, address, and contact information.
- The admin can edit the details of an existing branch.
- The admin can delete a branch from the list.
- The admin can sort branches by name or location.
- The admin can search for specific branches by name or location.

#### Alternative Flow
None
#### Quality Requirements:

- The system should enable efficient management of multiple branches, with real-time updates.
- Branch data should be easy to edit and manage, with clear sorting and searching options.
- The system should prevent data conflicts when multiple users manage branches simultaneously.
- Branch deletions should be protected by warnings when active data (e.g., orders, user accounts) is linked.

#### Exception Flow
- If the admin tries to delete a branch that is associated with active orders or user accounts, the system displays a warning message.
- If the admin tries to add a branch with the same name or address as an existing branch, the system displays an error message.The admin is logged in to the system.

### Use Case 17: Manage Table Assignments

#### Primary Actor
Admin

#### Goal
To allow the admin to manage table assignments.

#### Precondition
The admin is logged in to the system.

#### Postcondition
The admin can assign tables to specific branches.

#### Trigger
The admin clicks on the "Tables" section from the navigation pane.

#### Basic Flow
- The system displays the list of tables and their current assignments.
- The admin can assign a table to a specific branch.
- The admin can reassign a table to a different branch.
- The admin can remove a table assignment.
- The admin can sort tables by branch or table number.
- The admin can search for specific tables by number or branch.

#### Alternative Flow
None
#### Quality Requirements:

- The table assignment process should be quick and intuitive, with real-time updates.
- The system should ensure that table assignments and reassignments are handled without delays.
- The system should prevent assigning tables to non-existent branches or when conflicts with orders exist.
- The user interface should allow easy sorting and searching of table assignments.
#### Exception Flow
- If the admin tries to assign a table that is already assigned, the system displays a warning message.
- If the admin tries to remove a table assignment that is associated with active orders, the system displays a warning message.
- If the admin tries to assign a table to a branch that does not exist, the system displays an error message.

### Use Case 18: Change Theme

#### Primary Actors
- Admin
- Manager
- Customer

#### Goal
To allow users to change the theme of the application.

#### Precondition
The user is logged in to the system.

#### Postcondition
The user's theme preference is updated.

#### Trigger
The user clicks on the "Settings" section from the navigation pane.

#### Basic Flow
- The system displays the settings page with the theme options.
- The user can select the desired theme (e.g., light, dark, default).

#### Alternative Flow
- Managers and admins can change the theme for the entire system.
#### Quality Requirements:

- The theme-changing process should be immediate, with a preview before final application.
- The system should handle theme changes without impacting the functionality or performance of the application.
- The interface should be accessible for both role-specific and global theme changes.
- The system must ensure that theme changes do not conflict with ongoing sessions.

#### Exception Flow
None

### Use Case 19: View Privacy Policy

#### Primary Actors
- Admin
- Manager
- Customer

#### Goal
To allow users to view the privacy policy of the application.

#### Precondition
The user is logged in to the system.

#### Postcondition
The user can access the privacy policy.

#### Trigger
The user clicks on the "Settings" section from the navigation pane.

#### Basic Flow
- The system displays the settings page with a link to the privacy policy.
- The user clicks on the privacy policy link to view the policy.
- The system displays the privacy policy in a default browser.

#### Alternative Flow
None
#### Quality Requirements:

- The privacy policy should be easily accessible from any section of the application.
- The system should ensure that the privacy policy is displayed in a secure, read-only format.
- Navigation back to the main application should be simple and intuitive.
- The system should ensure that privacy policies load quickly without external delays.

#### Exception Flow
None