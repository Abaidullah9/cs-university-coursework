# Automated Menu Ordering System

## Abstract

The Automated Food Ordering System solves issues like long wait times, order mistakes, and reliance on waitstaff by allowing customers to select tables, browse menus, and place orders directly from a table screen. Customer can pay for their food. A manager oversees order fulfillment and overall restaurant operations, while an admin manages the menu, promotional deals, accounts, and branches.

## Introduction

Many restaurants struggle with long wait times, order errors due to human intervention, and high labor costs, which can negatively impact customer satisfaction and overall efficiency. The reliance on waitstaff for taking orders can lead to delays and mistakes, affecting the dining experience.

The Automated Food Ordering System addresses these challenges by providing several advantages. It eliminates the need for waitstaff, allowing customers to sit at a table and start browsing the menu using a screen at their table, where they can place orders directly. Customers can customize their orders, view the status of their orders, and pay for their meals through the system. This automated process reduces wait times, minimizes order errors, and enhances the overall dining experience.

The platform includes various functionalities, such as a comprehensive menu display that allows customers to view food items, read descriptions, and check prices. The system enables customers to customize their orders based on preferences, such as portion sizes or ingredient modifications.

The manager oversees order fulfillment and overall restaurant operations, ensuring smooth kitchen functionality and addressing any service issues. Meanwhile, the admin manages the menu, promotional deals, and discounts, with the ability to update or modify items as necessary to provide customers with the latest offerings. Both the manager and admin must sign up and log in, ensuring secure access and control over their respective areas.

## Problem Statement

Traditional restaurant ordering systems can cause inefficiencies, delays, and errors. Customers experience long waits, incorrect orders, and limited status updates, while manual processing increases mistakes and slows service.

## Objectives

- **Enhanced Customer Experience:**
  Allow customers to browse menus, place orders, and pay directly from their table.
- **Streamlined Order Processing:**
  Automatically send orders to the counter, reducing wait times and minimizing errors.
- **Order Customization & Tracking:**
  Enable customers to customize orders and receive real-time order status updates.
- **Customer Feedback:**
  Let customers rate their meals and provide feedback.
- **Waitstaff Assistance:**
  Allow customers to call a waiter for assistance when needed.
- **Manager Oversight:**
  Provide managers with the ability to oversee and track customer orders at the counter.
- **Admin Control:**
  Allow admins to manage food products, deals, accounts, and branches.
- **User-Friendly Interface:**
  Offer light and dark mode options for customer comfort.

## Tools and Technologies

The Automated Food Ordering System will be developed using the following tools and technologies

### Core Development Tools

- **[WinUI3](https://learn.microsoft.com/en-us/windows/apps/winui/winui3/):** For building modern Windows apps.
- **[XAML](https://learn.microsoft.com/en-us/visualstudio/xaml-tools/xaml-overview):** For designing user interfaces.
- **[C#](https://docs.microsoft.com/en-us/dotnet/csharp/):** For backend development.

### Database and Storage

- **[PostgreSQL](https://www.postgresql.org/):** For database storage.
- **[Supabase](https://supabase.io/):** For database hosting and management.
- **[Azure Data Studio](https://docs.microsoft.com/en-us/sql/azure-data-studio/):** For database queries and management.

### Version Control and Collaboration

- **[Hackmd](https://hackmd.io/):** For collaborative writing and sharing.
- **[Online Gannt](https://onlinegantt.com/):** For project management and scheduling.
- **[GitHub](https://github.com/):** For version control and collaboration.
- **[Whatsapp](https://www.whatsapp.com/):** For communication and updates.

### Design and Prototyping

- **[Figma](https://www.figma.com/):** For wireframing and prototyping.
- **[Exalidraw](https://excalidraw.com/):** For creating rough diagrams and sketches.
- **[Adobe Illustrator](https://www.adobe.com/products/illustrator.html):** For illustrations and design.

### Development Environments

- **[Visual Studio](https://visualstudio.microsoft.com/):** For software development.
- **[Visual Studio Code](https://code.visualstudio.com/):** For code editing and documentation.

### Documentation

- **[Microsoft Office Suite](https://www.microsoft.com/en-us/microsoft-365/microsoft-office):** For documentation.

### Hardware Tools

- **Tablet or Touch Screen:** For customers to browse menus and place orders.
- **Computer or Laptop:** For managers and admins to oversee operations and manage the system.
- **Internet Connection:** To enable communication between devices and the central system.

## Vision

Our vision is to create a seamless and efficient dining experience for customers and restaurant staff by automating the ordering process, reducing wait times, and enhancing customer satisfaction.

## Scope and Features

The scope of Automated Food Ordering System includes the following features

### Customer Features

- **Table Selection:** Customers can select a table and start browsing the menu from a screen installed at their table.
- **Menu Browsing:** The system provides a detailed menu display with descriptions and prices, allowing customers to view available items.
- **Order Placement:** Customers can place orders directly through the table screen, eliminating the need for waitstaff.
- **Customization:** Customers can customize their orders, such as modifying ingredients or selecting portion sizes.
- **Order Tracking:** Customers will be able to view real-time updates on their order status.
- **Payment Integration:** Customers can pay for their orders directly from the system using integrated payment options.
- **Feedback Mechanism:** After their meal, customers can rate their experience and provide feedback through the system.
- **Waitstaff Assistance:** If needed, customers can request assistance from waitstaff using the system.

### Manager Features

- **Order Management:** The system provides managers with an interface to oversee and track all customer orders.
- **Operational Monitoring:** Managers can monitor restaurant operations, ensuring smooth kitchen functionality and addressing any order or service-related issues.
- **Fulfillment Supervision:** Managers ensure that orders are fulfilled efficiently and on time.

### Admin Features

- **Menu Management:** Admins can update, modify, or remove menu items, including adding new offerings or deals.
- **Promotional Deals:** Admins can manage promotional deals, discounts, and special offers.
- **Account Management:** Admins oversee user accounts, including managers, waitstaff, and other restaurant employees.
- **Branch Management:** The system allows admins to manage multiple branches from a centralized interface.

### User Interface (UI) Features

- **Light/Dark Mode:** The system offers light and dark mode options for enhanced user comfort.
- **Easy Navigation:** The interface will be designed for simple navigation, ensuring a smooth user experience for both customers and restaurant staff.

## Requirements

TODO Review and update requirements priority high

### Functional Requirements

#### Actors

There are three actors

- Admin
- Custumer
- Manager

#### Admin Functional Requirement
-	The admin shall be able to add and remove menu items.
-	The admin shall be able to manage all customer accounts.
-	The admin shall be able to manage all manager accounts.
-	The admin shall be able to update the system, including the menu, offers, and features.
-	The admin shall be able to create and modify special offers, such as discounts and promotions.

#### Customer Functional Requirement

- The system shall allow customers to view the menu with detailed item descriptions, prices, and availability.
- The system shall enable customers to place and customize their orders directly from a table screen.
- The system shall allow customers to receive real-time updates on the status of their orders.
- The system shall enable customers to pay for their orders through integrated payment options.
- The system shall allow customers to rate their meals and provide feedback.
- The system shall enable customers to call for waiter assistance through the interface.

#### Manager Functional Requirement

- The system shall allow managers to track and oversee all customer orders, ensuring timely fulfillment.
- The system shall allow managers to view the history of customer orders for reporting and analysis purposes.
- The system shall allow managers to monitor and update the availability of menu items and inventory levels.
- The system shall enable managers to recieve notifications for call requests from customers.

### Non-Functional Requirements

#### Usability
##### Intuitive User Interface:
-	Make sure you use the same icons and label to avoid confusion.
-	Tooltips and On-Screen Hints for New Users Easy-to-use user interface that can be learned quickly without prior experience.
-	Responsive Design Support multiple screen sizes (mobile, tablets and desktops), touchscreen users.
-	Better touch (swipes and taps) interaction.
##### Accessibility:
-	For visually impaired user, give High contrast mode.
-	Allow light and dark mode switching
-	Support for bigger font sizes to read.
-	Be inclusive .
###### Multilingual Support:
-	Support dynamic language switching without page reloads.
-	Provide translations for menu items, order statuses, and payment instructions.
-	Implement localization for currency and date formats based on the user’s region.


#### Reliability
 ##### System Uptime:
-	Ensure 99.9% uptime during restaurant working hours.
-	Provide automated alerts for downtime or system errors. 
##### Data Backup and Recovery:
-	Schedule automatic daily and incremental backups to prevent data loss.
-	Store backups in secure, off-site locations.
-	Provide recovery tools to restore data quickly in case of failure.
 ##### Fault Tolerance:
-	Implement caching to store temporary orders if the internet goes down.
-	Ensure automatic syncing of orders when the connection is restored.
-	Log errors and provide mechanisms for quick recovery or manual fixes.

#### Performance
##### Fast Order Processing:
-	Ensure sub-second response time for menu navigation and order placement.
-	Display real-time updates on order status for both customers and kitchen staff.

##### Scalability:
-	Support up to hundreds of concurrent users without performance degradation.
-	Optimize backend queries to ensure fast data retrieval.
-	Conduct load testing to identify bottlenecks and ensure smooth performance.

#### Security
 ##### Authentication:
-	Implement strong password policies (e.g., 8+ characters, alphanumeric).
-	Support two-factor authentication (2FA) for admins and managers.
  ##### Authorization:
-	Use role-based access control  to restrict access to specific features.
-	Ensure that managers can only view restaurant-related data, while admins have broader control.
  ##### Payment Security:
-	Use PCI DSS-compliant payment gateways for secure transactions.
-	Ensure secure payment flow with tokenization to prevent data breaches.
  ##### Data Encryption:
-	Use encryption protocols  for sensitive data in transit and at rest.
-	Secure user accounts, personal data, and payment information to prevent leaks.

#### Scalability

###### Branch Management:
-	Allow seamless addition of new restaurant branches without affecting the system.
-	Ensure that each branch has its own configurable menu and reports.
 ##### Cloud Support:
-	Use a cloud-hosted database like PostgreSQL on Supabase for efficient data handling.
-	Support auto-scaling to accommodate increased traffic during peak hours.
-	Implement redundancy mechanisms to ensure availability in case of server failure.
##### Table Screens or Tablets
-	Each table gets its own tablet or screen, so customers can:
1.	Browse the menu
2.	Place orders
3.	Pay without calling a waiter
4.	Keeps things fast and smooth.
5.	Devices should be easy to use and checked regularly to avoid any glitches.
 ##### Laptops or PCs for Managers and Admins
-	Managers and staff use them to:
1.	Track orders and customer data
2. Update menus and manage employee schedules
3.It’s where all the behind-the-scenes work happens, like generating reports.
4. Important to keep everything secure since sensitive info like sales numbers will be stored here.
 ##### High-Speed Internet
-	A reliable connection is essential to:
1.	Sync orders with the kitchen in real-time
2.	Keep managers updated through their dashboards
3.	A backup connection (like a second broadband line or 4G/5G) ensures smooth operations during outages.
 ##### Cloud Server for Data Storage
-	Store important stuff—like orders, user accounts, and payments—in the cloud (e.g., Supabase) to:
1.	Keep everything secure and accessible from anywhere
2.	Ensure regular backups to avoid data loss if something goes wrong
##### POS Devices for Payments
-	Use POS devices for:
1.	Card and contactless payments
2.	Keeping payment records in sync with the system
3.	Mobile POS devices are great for letting waiters take payments at the table, making things easier for customers.

#### Maintainability
 ##### Modular Design:
-	Ensure system components (UI, database, payment gateway) can be updated independently.
-	Use microservices architecture to minimize dependencies between features.
##### Clear Documentation:
-	Provide user guides for employees and technical documentation for developers.
-	Ensure documentation is kept up-to-date with every system update.
##### Version Control:
-	Use GitHub to manage codebase changes and track progress.
-	Implement branch-based workflows for collaborative development and easy rollbacks.


#### Business Requirements

1. Customer Experience & Engagement:
   Table Selection & Menu Browsing: Customers can select a table and explore the menu through a screen installed at each table.
   Order Customization: Customers can customize their orders (e.g., ingredient changes, portion sizes).
   Order Placement & Status Tracking: Orders are placed directly from the table and sent to the kitchen, with real-time status updates shown on the screen.
   Payment Integration: Customers can pay directly through the system using integrated payment options.
   Feedback & Rating: After the meal, customers can leave feedback and rate their dining experience.
   Call Waitstaff Option: Customers can request assistance through the interface when needed.

2. Managerial Oversight & Operations:
   Order Management: Managers oversee and monitor the status of customer orders, ensuring they are fulfilled efficiently.
   Inventory & Menu Availability Management: Managers track inventory levels and update availability in real-time to reflect on customer interfaces.
   Call Notifications: Managers receive notifications for customer requests, such as assistance calls.
   Order History Reports: Managers can access order history for performance tracking and reporting.

3. Admin Control & Restaurant Management:
   Menu Management: Admins can add, edit, or remove food items and update descriptions or prices.
   Promotional Deal Management: Admins create, modify, or delete special deals and discounts.
   User Account Management: Admins manage user accounts for managers and staff, including roles and permissions.
   Branch Management: Admins can manage multiple restaurant branches from a central interface.
   System Roles & Permissions: Admins assign access permissions to managers and other users based on their roles.

4. User Interface (UI) & Accessibility:
   Light/Dark Mode: Offer light and dark mode options for comfort.
   User-Friendly Navigation: Ensure the system is easy to use for all customers, staff, and managers.
   Responsive Design: Make the system adaptable to various screen sizes (tablet, mobile, laptop).

5. System Reliability & Performance:
   Real-Time Order Processing: Ensure orders are processed immediately to avoid delays.
   Simultaneous User Handling: Handle multiple users accessing the system without performance issues.
   24/7 Availability: Ensure system uptime during restaurant hours.
   Backup & Recovery: Implement backups to prevent data loss.

6. Security & Compliance:
   User Authentication & Authorization: Implement secure login for admins and managers.
   Payment Security: Ensure secure payment handling with encryption to protect customer information.

Role-Based Access Control: Restrict access based on user roles (Admin, Manager, Customer).
Data Encryption: Encrypt sensitive information to ensure data privacy.

7. Scalability & Future Growth:
   Multi-Branch Support: The system should be able to support multiple branches seamlessly.
   Modular Design: Ensure the system can be easily maintained and upgraded.
   Documentation for Future Development: Provide clear documentation for further enhancements and development.

8. Communication & Collaboration
   Version Control & Team Collaboration: Use GitHub for version control and team development.
   Communication Tools: Utilize WhatsApp and Hackmd for quick communication and collaboration.

#### Physical Requirements

Table Screens or Tablets: One device per table for browsing menus, placing orders, and payments.
Laptops/PCs: For managers and admins to monitor and manage the system.
Internet Connection: High-speed internet to ensure smooth data synchronization across devices.
Server or Cloud Infrastructure: A cloud-hosted server (e.g., Supabase) for storing orders, user accounts, and system data.
POS Devices: For integrated payment processing if physical payment terminals are needed.

#### Development Requirements

Programming Language: C# for backend logic development.
UI Development Framework: WinUI 3 and XAML for building the user interface.
Database System: PostgreSQL for data storage, hosted on Supabase.
Development Tools: Visual Studio and Visual Studio Code for code development and documentation.
Collaboration Tools:
GitHub: For version control.
Hackmd: For collaborative documentation.
WhatsApp: For team communication and updates.

Prototyping Tools: Figma and Exalidraw for design mockups and system diagrams.
Testing and Deployment: Azure Data Studio for querying and testing the database

## Wireframes

### Navigation

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Navigation.png)

| Component | Admin                                                   | Manager                                                  | Customer                                                  |
| --------- | ------------------------------------------------------- | -------------------------------------------------------- | --------------------------------------------------------- |
| T1        | As an admin, I shall navigate to the previous page      | As a manager, I shall navigate to the previous page      | As a customer, I shall navigate to the previous page      |
| T2        | As an admin, I shall open and close the navigation pane | As a manager, I shall open and close the navigation pane | As a customer, I shall open and close the navigation pane |
| T3        | As an admin, I shall minimize the window                | As a manager, I shall minimize the window                | As a customer, I shall minimize the window                |
| T4        | As an admin, I shall maximize the window                | As a manager, I shall maximize the window                | As a customer, I shall maximize the window                |
| T5        | As an admin, I shall close the window                   | As a manager, I shall close the window                   | As a customer, I shall close the window                   |
| T6        | As an admin, I shall view the contents of a page        | As a manager, I shall view the contents of a page        | As a customer, I shall view the contents of a page        |
| T7        | As an admin, I shall navigate to different pages        | As a manager, I shall navigate to different pages        | As a customer, I shall navigate to different pages        |
| T8        | As an admin, I shall navigate to settings               | As a manager, I shall navigate to settings               | As a customer, I shall navigate to settings               |

### Settings Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Settings.png)

| Component | Admin                                                                              | Manager                                                                             | Customer                                                                             |
| --------- | ---------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| T1        | As an admin, I shall use radio buttons to select the theme (Light, Dark, Default). | As a manager, I shall use radio buttons to select the theme (Light, Dark, Default). | As a customer, I shall use radio buttons to select the theme (Light, Dark, Default). |
| T2        | As an admin, I shall have a button to sign out of the application.                 | As a manager, I shall have a button to sign out of the application.                 | As a customer, I shall have a button to sign out of the application.                 |
| T3        | As an admin, I shall have a link to the privacy policy.                            | As a manager, I shall have a link to the privacy policy.                            | As a customer, I shall have a link to the privacy policy.                            |

### Sign In Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Signin.png)

| Component | Admin                                                       | Manager                                                    |
| --------- | ----------------------------------------------------------- | ---------------------------------------------------------- |
| T1        | As an admin, I shall change the role to manager or customer | As a manager, I shall change the role to admin or customer |
| T2        | As an admin, I shall enter the username                     | As a manager, I shall enter the username or table ID       |
| T3        | As an admin, I shall enter the password                     | As a manager, I shall enter the password                   |
| T4        | As an admin, I shall check the "Keep me signed in" box      | As a manager, I shall check the "Keep me signed in" box    |
| T5        | As an admin, I shall go to learn more                       | As a manager, I shall go to learn more                     |
| T6        | As an admin, I shall sign in                                | As a manager, I shall sign in                              |

### Home Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Customer-Home.png)

| Component | Customer                                                                      |
| --------- | ----------------------------------------------------------------------------- |
| T1        | As a customer, I shall see a Call for Help button.                            |
| T2        | As a customer, I shall browse a Carousel of Deals by swiping to left or right |
| T3        | As a customer, I shall scroll through Top Trending Items.                     |
| T4        | As a customer, I shall scroll through Top Rated Items.                        |
| T5        | As a customer, I shall tap to check out a deal.                               |
| T6        | As a customer, I shall tap to view more details of a deal.                    |
| T7        | As a customer, I shall tap to add an item to the cart.                        |
| T8        | As a customer, I shall tap to discover more via links to different pages.     |

### Category Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Customer-Category.png)

| Component | Customer                                                                    |
| --------- | --------------------------------------------------------------------------- |
| T1        | As a customer, I shall scroll through the list of items in the subcategory. |

### Cart Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Customer-Cart.png)

| Component | Customer                                                                                       |
| --------- | ---------------------------------------------------------------------------------------------- |
| T1        | As a customer, I shall see a list of items in my cart that are not yet ordered.                |
| T2        | As a customer, I shall view a list of items that are already ordered.                          |
| T3        | As a customer, I shall access my order history with a list of past orders.                     |
| T4        | As a customer, I shall have a bin icon to remove an item that has not been ordered yet.        |
| T5        | As a customer, I shall have a button to complete my pending order, displaying the total price. |
| T6        | As a customer, I shall have a button to write a review for an ordered item.                    |

### Add to Cart Dialog

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Customer-AddToCartDialog.png)

| Component | Customer                                                                             |
| --------- | ------------------------------------------------------------------------------------ |
| T1        | As a customer, I shall select the item size (Small, Medium, Large).                  |
| T2        | As a customer, I shall adjust the quantity of the item using plus and minus buttons. |
| T3        | As a customer, I shall select toppings using radio buttons (No, Yes).                |
| T4        | As a customer, I shall tap to select a card of topping.                              |
| T5        | As a customer, I shall choose toppings from multiple selectable cards.               |
| T6        | As a customer, I shall have a button to add the item to my cart.                     |
| T7        | As a customer, I shall have a button to cancel and close the dialog.                 |

### Call for Help Dialog

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Customer-CallForHelpDialog.png)

| Component | Customer                                                      |
| --------- | ------------------------------------------------------------- |
| T1        | As a customer, I shall use cancel button to close the dialog. |

### Sign out Dialog

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Customer-SignoutDialog.png)

| Component | Customer                                                       |
| --------- | -------------------------------------------------------------- |
| T1        | As a customer, I shall call the manager to enter the password. |
| T2        | As a customer, I shall enter the manager's password.           |

### Deal Details Dialog

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Customer-DealDetailsDialog.png)

| Component | Customer                                         |
| --------- | ------------------------------------------------ |
| T1        | As a customer, I shall tap to cancel the dialog. |

### Rate Item Dialog

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Customer-RateItemDialog.png)

| Component | Customer                                         |
| --------- | ------------------------------------------------ |
| T1        | As a customer, I shall tap to rate the item.     |
| T2        | As a customer, I shall tap to close the dialog.  |
| T3        | As a customer, I shall tap to submit the rating. |

### Orders Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Manager-Orders.png)

| Component | Manager                                                                                        |
| --------- | ---------------------------------------------------------------------------------------------- |
| T1        | As a manager, I shall use this button to select all items.                                     |
| T2        | As a manager, I shall use this button to deselect all items.                                   |
| T3        | As a manager, I shall use this button close the selected items.                                |
| T4        | As a manager, I shall order the items by any of the columns.                                   |
| T5        | As a manager, I shall search for specific items by any of the columns.                         |
| T6        | As a manager, I shall use this button clear the search results.                                |
| T7        | As a manager, I shall use this button to search for items.                                     |
| T8        | As a manager, I shall change the status of the item to "Ready", "Completed", or "In Progress". |
| T9        | As a manager, I shall see a grid view of all items.                                            |
| T10       | As a manager, I shall select an item                                                           |

### History Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Manager-History.png)

| Component | Manager                                                           |
| --------- | ----------------------------------------------------------------- |
| T1        | As a manager, I shall pick a date to view the history of orders.  |
| T2        | As a manager, I shall use this button to clear the selected date. |

### Menu Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Manager-Menu.png)

| Component | Manager                                                               |
| --------- | --------------------------------------------------------------------- |
| T1        | As a manager, I shall use this button to mark an item as in-stock     |
| T2        | As a manager, I shall use this button to mark an item as out-of-stock |

### Accounts Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Admin-Accounts.png)

| Component | Admin                                                               |
| --------- | ------------------------------------------------------------------- |
| T1        | As an admin, I shall use this button to add a new account.          |
| T2        | As an admin, I shall use this button to remove an existing account. |
| T3        | As an admin, I shall use this button to update an existing account. |
| T4        | As an admin, I shall use this button to write a custom query.       |

### Branches Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Admin-Branches.png)

| Component | Admin                                                              |
| --------- | ------------------------------------------------------------------ |
| T1        | As an admin, I shall use this button to add a new branch.          |
| T2        | As an admin, I shall use this button to remove an existing branch. |
| T3        | As an admin, I shall use this button to update an existing branch. |

### Tables Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Admin-Tables.png)

| Component | Admin                                                             |
| --------- | ----------------------------------------------------------------- |
| T1        | As an admin, I shall use this button to add a new table.          |
| T2        | As an admin, I shall use this button to remove an existing table. |
| T3        | As an admin, I shall use this button to update an existing table. |

### Products Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Admin-Products.png)

| Component | Admin                                                               |
| --------- | ------------------------------------------------------------------- |
| T1        | As an admin, I shall use this button to add a new product.          |
| T2        | As an admin, I shall use this button to remove an existing product. |
| T3        | As an admin, I shall use this button to update an existing product. |

### Deals Page

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Admin-Deals.png)

| Component | Admin                                                            |
| --------- | ---------------------------------------------------------------- |
| T1        | As an admin, I shall use this button to add a new deal.          |
| T2        | As an admin, I shall use this button to remove an existing deal. |
| T3        | As an admin, I shall use this button to update an existing deal. |
| T4        | As an admin, I shall use this button to edit the deal items.     |

### Deal Items Dialog

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Admin-DealItemsDialog.png)

| Component | Admin                                                                          |
| --------- | ------------------------------------------------------------------------------ |
| T1        | As an admin, I shall use this button to add a new item to the deal.            |
| T2        | As an admin, I shall use this button to remove an existing item from the deal. |
| T3        | As an admin, I shall use this button to close the dialog.                      |

### Write custom query Dialog

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/Admin-WriteCustomQueryDialog.png)

| Component | Admin                                                      |
| --------- | ---------------------------------------------------------- |
| T1        | As an admin, I shall write a custom query.                 |
| T2        | As an admin, I shall use this button to execute the query. |
| T3        | As an admin, I shall use this button to close the dialog.  |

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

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

#### Quality Requirements

- The theme-changing process should be immediate, final application.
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

#### Quality Requirements

- The system should ensure that the privacy policy is displayed in a secure, read-only format.

#### Exception Flow

None

## User Stories

### Admin

#### Sign In

- As an admin,\
  I want to securely sign in to the system,\
  So that I can access the admin interface and manage the restaurant's operations.

#### Sign Out

- As an admin,\
  I want to sign out of the system,\
  So that I can log out and return to the sign in page.

#### Manage Menu

- As an admin,\
  I want to add menu items,\
  So that I can keep the restaurant's menu updated for customers.
- As an admin,\
  I want to edit menu items,\
  So that I can keep the restaurant's menu updated for customers.
- As an admin,\
  I want to delete menu items,\
  So that I can keep the restaurant's menu updated for customers.

#### Manage Promotional Deals

- As an admin,\
  I want to create promotional deals,\
  So that I can keep up with current promotional deals.
- As an admin,\
  I want to edit promotional deals,\
  So that I can keep up with current promotional deals.
- As an admin,\
  I want to delete promotional deals,\
  So that I can keep up with current promotional deals.

#### Manage User Accounts

- As an admin,\
  I want to add user accounts,\
  So that I can manage access to the system for managers and other admins.
- As an admin,\
  I want to edit user accounts,\
  So that I can manage access to the system for managers and other admins.
- As an admin,\
  I want to delete user accounts,\
  So that I can manage access to the system for managers and other admins.

#### Manage Branches

- As an admin,\
  I want to add branch information,\
  So that I can manage multiple restaurant branches.
- As an admin,\
  I want to edit branch information,\
  So that I can manage multiple restaurant branches.
- As an admin,\
  I want to delete branch information,\
  So that I can manage multiple restaurant branches.

#### Manage Table Assignments

- As an admin,\
  I want to manage table assignments,\
  So that I can assign tables to specific branches.
- As an admin,\
  I want to reassign tables,\
  So that I can reassign tables to different branches.
- As an admin,\
  I want to remove table assignments,\
  So that I can manage table assignments efficiently.

#### Change Theme

- As an admin,\
  I want to change the theme of the application,\
  So that I can customize the interface to my preference and enhance my user experience.

#### View Privacy Policy

- As an admin,\
  I want to view the privacy policy of the application,\
  So that I can understand how my data is handled and ensure my privacy is protected.

### As a Manager

#### Sign In as Manager

- As a manager,\
  I want to sign in to the system,\
  So that I can access the manager interface and oversee restaurant operations.

#### Sign In as Customer

- As a manager,\
  I want to sign in as a customer,\
  So that I can set up a table for dining and place orders.

#### Sign Out

- As a manager,\
  I want to sign out of the system,\
  So that I can securely log out after completing my tasks.

#### Manage Orders

- As a manager,\
  I want to manage customer orders,\
  So that I can track order status and ensure timely processing.

#### Order History

- As a manager,\
  I want to view the history of customer orders,\
  So that I can analyze past data and identify trends.

#### Manage Availability of Menu Items

- As a manager,\
  I want to monitor and update the availability of menu items,\
  So that I can ensure accurate information for customers.

#### Change Theme

- As a manager,\
  I want to change the theme of the application,\
  So that I can customize the interface to my preference and enhance my user experience.

#### View Privacy Policy

- As a manager,\
  I want to view the privacy policy of the application,\
  So that I can understand how my data is handled and ensure my privacy is protected.

### Customer

#### Browse Menu

- As a customer,\
  I want to view the restaurant's menu,\
  So that I can select items to order for my meal.

#### Browse Deals

- As a customer,\
  I want to view available deals,\
  So that I can add deal items to my cart for purchase.

#### Browse Deal Details

- As a customer,\
  I want to view details of a specific deal,\
  So that I can learn more about the deal and decide if I want to order it.

#### Add Item to Cart

- As a customer,\
  I want to add an item to my cart,\
  So that I can place an order for the selected item.

#### Place Order

- As a customer,\
  I want to place an order for the items in my cart,\
  So that I can complete my meal purchase and receive my order.

#### View Order Status

- As a customer,\
  I want to view the status of my order,\
  So that I can track the progress of my meal preparation.

#### Call for Help

- As a customer,\
  I want to call for help from the waitstaff,\
  So that I can get assistance with my order or any other issues.

#### Provide Feedback

- As a customer,\
  I want to provide feedback on my dining experience,\
  So that I can share my thoughts and help improve the restaurant's service.

#### Change Theme

- As a customer,\
  I want to change the theme of the application,\
  So that I can customize the interface to my preference and enhance my user experience.

#### View Privacy Policy

- As a customer,\
  I want to view the privacy policy of the application,\
  So that I can understand how my data is handled and ensure my privacy is protected.

## Story Boards

These storyboards illustrate the user journey for different scenarios in the Automated Menu Ordering System. The storyboards cover the following scenarios:

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/StoryBoard.png)

## Proposed Methodology/System

We are using the **Agile methodology** with an **iterative and incremental approach** for the development of the Automated Menu Ordering System. This ensures user feedback, continuous testing, and improvement throughout the process.

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/images/AgileMethodology.png)

### Key Steps

- **Define Scope and Requirements**: Clearly outline project goals, gather requirements, and create user stories and use cases.
- **Plan the Product**: Develop a product roadmap and prioritize features based on importance.
- **Brainstorm Ideas**: Collaborate on ideas, features, and design concepts to shape the product.
- **Develop in Cycles**: Build the product in short iterations, focusing on delivering essential features first.
- **Deliver the Product**: Release versions of the product in stages, gather feedback, and refine accordingly.
- **Review Incrementally**: Evaluate each product increment, collect feedback, and adjust for the next iteration.
- **Plan the Next Iteration**: Use feedback and new requirements to plan upcoming development cycles.
- **Ensure Product Acceptance**: Verify that the product aligns with user needs and expectations.
- **Release the Final Product**: Launch the completed product to users, ensuring it meets all requirements.

## Related Work

### Existing Systems

#### Ziosk Tabletop Tablets

Ziosk tabletop tablets are used in restaurants to provide customers with digital menus, ordering, and payment options. Customers can browse the menu, customize their orders, and pay directly from the tablet. This system has been successful in improving order accuracy, reducing wait times, and increasing customer satisfaction.
![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/images/ZioskTabletopTablets.png)

#### McDonald’s Self-Service Kiosks

Offers self-service kiosks for ordering food. Customers can browse the menu, customize their orders, and pay directly at the kiosk. This system has improved order accuracy and reduced wait times for customers. Though they are usually positioned in the restaurant rather than at tables.
![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/images/McDonaldsSelfServiceKiosks.png)

#### Chili’s Grill & Bar

Offers a tablet-based ordering system for customers. The system allows customers to browse the menu, place orders, and pay directly from the tablet. This company has seen increased customer satisfaction and faster service times with this technology. Our system is also inspired by this concept of digital ordering.
![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/images/ChilisTabletOrdering.png)

## Team Members Individual Tasks

### Rabia Nadeem (2023-CS-705)

TODO priority low

- do it yourself

### Abaid Ullah (2023-CS-713)

TODO priority low

- Database Design
- Abstract
- Introduction
- Problem Statement
- Objectives
- Use Cases
- User Story
- Proposed Methodology System

### Abdul Rahman (2023-CS-725)

TODO priority low

- GUI Design
- Wireframes
- Use Cases
- Application Flow
- StoryBoards
- Timeline/Gantt chart
- Database Connectivity
- Application Development

## Timeline/Gantt chart

The project timeline is divided into several phases, including planning, design, development, testing, and documentation. Each phase has specific tasks and milestones to ensure the project progresses smoothly and meets deadlines.

![image](https://raw.githubusercontent.com/abdbbdii/assets/refs/heads/main/diagrams/GanttChart.png)

## Data Gathering Approach

### First-hand Experience

- Restaurants will be visited to observe current systems.
- Managers and staff will be consulted to understand challenges.
- Notes will be taken on tools or software used for managing operations.

### Surveys and Interviews

- Surveys will be created for restaurant owners, staff, and customers to gather perspectives.
- Customer feedback surveys will be used to identify common preferences and complaints related to service, timing, and technology.

### Secondary Research

- Existing systems and case studies on restaurant management technologies will be analyzed.
- Software solutions, their features, and reviews will be examined to identify areas for improvement.

### Observation and Testing

- On-site tests will be conducted to assess system efficiency and document bottlenecks.
- Observations will be made during peak and off-peak hours to capture activity levels.

### Competitive Analysis

- Restaurants that have successfully implemented technology will be compared.
- Tools such as mobile apps and online reservation systems will be analyzed to inform solution design.

### User Feedback and Iterative Development

- Feedback loops will be established with staff and customers during prototyping.
- Ongoing feedback will guide solution design and functionality improvements.

## References

- [Ziosk Tabletop Tablets](https://www.ziosk.com/)
- [McDonald’s Self-Service Kiosks](https://www.mcdonalds.com/us/en-us.html)
- [Chili’s Grill & Bar Tablet Ordering](https://www.chilis.com/)
- [Agile Methodology](https://www.atlassian.com/agile)
- [Gantt Chart](https://www.smartdraw.com/gantt-chart/)
- [Database Design](https://www.lucidchart.com/pages/database-diagram/database-design)
- [Wireframes](https://www.figma.com/)
- [Use Cases](https://www.visual-paradigm.com/guide/use-case/use-case-basics/)
- [User Stories](https://www.atlassian.com/agile/project-management/user-stories)
- [Storyboards](https://www.storyboardthat.com/)
- [Proposed Methodology](https://www.scrum.org/resources/what-is-agile)
- [Related Work](https://www.researchgate.net/publication/328000013_Restaurant_Automation_System)
- [Data Gathering Approach](https://www.researchgate.net/publication/328000013_Restaurant_Automation_System)
- [Timeline/Gantt Chart](https://www.smartdraw.com/gantt-chart/)
- [References](https://www.researchgate.net/publication/328000013_Restaurant_Automation_System)
- [Image Credits](https://www.freepik.com/)
- [Image Credits](https://www.flaticon.com/)
- [Image Credits](https://www.unsplash.com/)
- [Image Credits](https://www.pexels.com/)
- [Image Credits](https://www.pixabay.com/)