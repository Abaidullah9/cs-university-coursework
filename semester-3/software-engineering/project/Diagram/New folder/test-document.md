## Unit level tests

### Sign in Page

![Sign in page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/signin-page.png)

#### Rules:

1. Table ID must be filled in case of customer.
2. Table ID must be a number in case of customer.
3. Table ID must be greater than 0 in case of customer.
4. Table ID must exist in the database in case of customer.
5. Username must be filled in case of Admin and Manager.
6. Password must be filled in case of Admin and Manager.
7. Login credentials must exist in the database in case of Admin and Manager.
8. Checking keep me signed in checkbox will keep the user signed in even after closing the application.

#### Test Cases:

**User type ComboBox: V1.0**

| Test Data | Expected Result               | Actual Result | Status |
| --------- | ----------------------------- | ------------- | ------ |
| On Click  | ComboBox shows the user types | As expected   | Pass   |

**Table ID Feild: V1.0**

| Test Data | Expected Result        | Actual Result | Status |
| --------- | ---------------------- | ------------- | ------ |
| empty     | Please fill all fields | As expected   | Pass   |
| 1         | Success                | As expected   | Pass   |
| abc       | Invalid table ID       | As expected   | Pass   |

**Username Feild: V1.0**

| Test Data | Expected Result        | Actual Result | Status |
| --------- | ---------------------- | ------------- | ------ |
| empty     | Please fill all fields | As expected   | Pass   |
| admin     | Success                | As expected   | Pass   |

**Password Feild: V1.0**

| Test Data | Expected Result        | Actual Result | Status |
| --------- | ---------------------- | ------------- | ------ |
| empty     | Please fill all fields | As expected   | Pass   |
| password  | Success                | As expected   | Pass   |

**Show Password Button: V1.0**

| Test Data | Expected Result | Actual Result | Status |
| --------- | --------------- | ------------- | ------ |
| On Click  | Show password   | As expected   | Pass   |

**Login Button: V1.0**

| Test Data           | Expected Result               | Actual Result | Status |
| ------------------- | ----------------------------- | ------------- | ------ |
| ID exist            | Redirect to home page         | As expected   | Pass   |
| Table ID not exist  | Table not found               | As expected   | Pass   |
| Wrong credentials   | Invalid username or password  | As expected   | Pass   |
| Admin credentials   | Redirect to admin dashboard   | As expected   | Pass   |
| Manager credentials | Redirect to manager dashboard | As expected   | Pass   |

**Keep me signed in CheckBox: V1.0**

| Test Data     | Expected Result                            | Actual Result | Status |
| ------------- | ------------------------------------------ | ------------- | ------ |
| User checks   | User will be signed in after a restart     | As expected   | Pass   |
| User unchecks | User will not be signed in after a restart | As expected   | Pass   |

### Home Page

![Home page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-home-page-1.png)

#### Rules:

1. Add to cart button should open a dialog box.

#### Test Cases:

**Add to cart Button: V1.0**

| Test Data | Expected Result                   | Actual Result | Status |
| --------- | --------------------------------- | ------------- | ------ |
| On Click  | Add item to cart dialog will open | As expected   | Pass   |

### Pizza Page

![Pizza page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-pizzas-page.png)

#### Rules:

1. Add to cart button should open a dialog box.

#### Test Cases:

**Add to cart Button: V1.0**

| Test Data | Expected Result                   | Actual Result | Status |
| --------- | --------------------------------- | ------------- | ------ |
| On Click  | Add item to cart dialog will open | As expected   | Pass   |

### Burger Page

![Burger page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-burgers-page.png)

#### Rules:

1. Add to cart button should open a dialog box.

#### Test Cases:

**Add to cart Button: V1.0**

| Test Data | Expected Result                   | Actual Result | Status |
| --------- | --------------------------------- | ------------- | ------ |
| On Click  | Add item to cart dialog will open | As expected   | Pass   |

### Drink Page

![Drink page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-drinks-page.png)

#### Rules:

1. Add to cart button should open a dialog box.

#### Test Cases:

**Add to cart Button: V1.0**

| Test Data | Expected Result                   | Actual Result | Status |
| --------- | --------------------------------- | ------------- | ------ |
| On Click  | Add item to cart dialog will open | As expected   | Pass   |

### Dessert Page

![Dessert page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-desserts-page.png)

#### Rules:

1. Add to cart button should open a dialog box.

#### Test Cases:

**Add to cart Button: V1.0**

| Test Data | Expected Result                   | Actual Result | Status |
| --------- | --------------------------------- | ------------- | ------ |
| On Click  | Add item to cart dialog will open | As expected   | Pass   |

### Cart Page

![Cart page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-cart-page.png)

#### Rules:

1. Remove button should remove the item from the cart.
2. Place order button should open a dialog box.
3. Rate button should open a dialog box.

#### Test Cases:

**Remove Button: V1.0**

| Test Data | Expected Result                    | Actual Result | Status |
| --------- | ---------------------------------- | ------------- | ------ |
| On Click  | Item will be removed from the cart | As expected   | Pass   |

**Place Order Button: V1.0**

| Test Data | Expected Result              | Actual Result | Status |
| --------- | ---------------------------- | ------------- | ------ |
| On Click  | Place order dialog will open | As expected   | Pass   |

**Rate Button: V1.0**

| Test Data | Expected Result       | Actual Result | Status |
| --------- | --------------------- | ------------- | ------ |
| On Click  | Rate dialog will open | As expected   | Pass   |

### Add item to cart Dialog

![Add item to cart dialog](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-place-an-order-dialog-1.png)

#### Rules:

1. Quantity must be a number.
2. Quantity must be greater than 0.
3. Quantity must be less than or equal to the 6 quantity.
4. Option must be selected to show toppings.
5. Item must support toppings if selected.
6. Item must support size if selected.
7. Confirm button should add the item to the cart.
8. Cancel button should close the dialog box.

#### Test Cases:

**Quantity Selector: V1.0**

| Test Data      | Expected Result    | Actual Result | Status |
| -------------- | ------------------ | ------------- | ------ |
| less than 1    | Should be rejected | As expected   | Pass   |
| 1              | Should be accepted | As expected   | Pass   |
| 6              | Should be accepted | As expected   | Pass   |
| greater than 6 | Should be rejected | As expected   | Pass   |

**Toppings Selector: V1.0**

| Test Data          | Expected Result | Actual Result | Status |
| ------------------ | --------------- | ------------- | ------ |
| On Click (Pizza)   | Show toppings   | As expected   | Pass   |
| On Click (Burger)  | Unavailable     | As expected   | Pass   |
| On Click (Drink)   | Unavailable     | As expected   | Pass   |
| On Click (Dessert) | Unavailable     | As expected   | Pass   |

**Size Selector: V1.0**

| Test Data                | Expected Result | Actual Result | Status |
| ------------------------ | --------------- | ------------- | ------ |
| On Select Medium (Pizza) | Show toppings   | As expected   | Pass   |
| On Select Large (Pizza)  | Show toppings   | As expected   | Pass   |
| On Select (Burger)       | Unavailable     | As expected   | Pass   |

**Add Button: V1.0**

| Test Data | Expected Result  | Actual Result | Status |
| --------- | ---------------- | ------------- | ------ |
| On Click  | Add item to cart | As expected   | Pass   |

**Cancel Button: V1.0**

| Test Data | Expected Result  | Actual Result | Status |
| --------- | ---------------- | ------------- | ------ |
| On Click  | Close dialog box | As expected   | Pass   |

### Place order Dialog

![Place order dialog](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-confirm-order-dialog.png)

#### Rules:

1. Confirm button should place the order.
2. Cancel button should close the dialog box.

#### Test Cases:

**Confirm Button: V1.0**

| Test Data | Expected Result | Actual Result | Status |
| --------- | --------------- | ------------- | ------ |
| On Click  | Place order     | As expected   | Pass   |

**Cancel Button: V1.0**

| Test Data | Expected Result  | Actual Result | Status |
| --------- | ---------------- | ------------- | ------ |
| On Click  | Close dialog box | As expected   | Pass   |

### Rate Dialog

![Rate dialog](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-rate-dialog.png)

#### Rules:

1. Rating must be greater than 0.
2. Rating must be less than or equal to 5.

#### Test Cases:

**Rating Selector: V1.0**

| Test Data   | Expected Result    | Actual Result | Status |
| ----------- | ------------------ | ------------- | ------ |
| less than 1 | Should be rejected | As expected   | Pass   |
| 1           | Should be accepted | As expected   | Pass   |
| 5           | Should be accepted | As expected   | Pass   |

**Confirm Button: V1.0**

| Test Data | Expected Result | Actual Result | Status |
| --------- | --------------- | ------------- | ------ |
| On Click  | Rate item       | As expected   | Pass   |

**Cancel Button: V1.0**

| Test Data | Expected Result  | Actual Result | Status |
| --------- | ---------------- | ------------- | ------ |
| On Click  | Close dialog box | As expected   | Pass   |

### Settings Page

![Settings page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/settings-page.png)

#### Rules:

1. Change theme radio buttons should change the theme.
2. Sign out button should sign out the user and redirect to the sign in page in case of Admin and Manager.
3. Sign out button should show a dialog box in case of customer.
4. Privacy policy button should open a web page.

#### Test Cases:

**Change Theme Radio Buttons: V1.0**

| Test Data        | Expected Result        | Actual Result | Status |
| ---------------- | ---------------------- | ------------- | ------ |
| On Select light  | Change theme to light  | As expected   | Pass   |
| On Select dark   | Change theme to dark   | As expected   | Pass   |
| On Select system | Change theme to system | As expected   | Pass   |

**Sign Out Button: V1.0**

| Test Data           | Expected Result          | Actual Result | Status |
| ------------------- | ------------------------ | ------------- | ------ |
| On Click (Admin)    | Redirect to sign in page | As expected   | Pass   |
| On Click (Manager)  | Redirect to sign in page | As expected   | Pass   |
| On Click (Customer) | Show dialog box          | As expected   | Pass   |

**Privacy Policy Button: V1.0**

| Test Data | Expected Result | Actual Result | Status |
| --------- | --------------- | ------------- | ------ |
| On Click  | Open web page   | As expected   | Pass   |

### Sign out Dialog

![Sign out dialog](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/customer-signout-dialog.png)

#### Rules:

1. If the manager password is incorrect, the dialog box should show an error message.
2. If the manager password is correct, the dialog box should sign out the user and redirect to the sign in page.
3. Cancel button should close the dialog box.
4. Confirm button should sign out the user and redirect to the sign in page.
5. Password must be filled.
6. Password must be the manager password.

#### Test Cases:

**Password Feild: V1.0**

| Test Data      | Expected Result        | Actual Result | Status |
| -------------- | ---------------------- | ------------- | ------ |
| empty          | Please fill all fields | As expected   | Pass   |
| password       | Success                | As expected   | Pass   |
| wrong password | Incorrect password     | As expected   | Pass   |

**Confirm Button: V1.0**

| Test Data | Expected Result       | Actual Result | Status |
| --------- | --------------------- | ------------- | ------ |
| On Click  | Sign out and redirect | As expected   | Pass   |

**Cancel Button: V1.0**

| Test Data | Expected Result  | Actual Result | Status |
| --------- | ---------------- | ------------- | ------ |
| On Click  | Close dialog box | As expected   | Pass   |

### Navigation

![Navigation pane](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/navigation-pane.png)

#### Rules:

1. Hamburgur menu should open the navigation pane.
2. Back button should go back to the previous page.
3. Navigation pane should be in open state when the window size is large.
4. Navigation pane should be in closed state when the window size is medium.
5. Navigation pane should be in hidden state when the window size is small.
6. Navigation item should navigate to the respective page.

#### Test Cases:

**Hamburgur Menu: V1.0**

| Test Data                   | Expected Result       | Actual Result | Status |
| --------------------------- | --------------------- | ------------- | ------ |
| On Click (previosly closed) | Open navigation pane  | As expected   | Pass   |
| On Click (previosly opened) | Close navigation pane | As expected   | Pass   |
| On Click (previosly hidden) | Open navigation pane  | As expected   | Pass   |

**Back Button: V1.0**

| Test Data       | Expected Result       | Actual Result | Status |
| --------------- | --------------------- | ------------- | ------ |
| On Click        | Go back               | As expected   | Pass   |
| On Click (Home) | Stay on the same page | As expected   | Pass   |

**Navigation Item: V1.0**

| Test Data | Expected Result  | Actual Result | Status |
| --------- | ---------------- | ------------- | ------ |
| On Click  | Navigate to page | As expected   | Pass   |

### Orders Page

![Orders page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/manager-orders-page.png)

#### Rules:

1. Clicking individual columns should sort the orders.
2. Clicking filter button should open filter dialog box.
3. Clicking choose status ComboBox should show options.
4. Choose status ComboBox should set the status of the selected orders.

#### Test Cases:

**Column Sorting: V1.0**

| Test Data | Expected Result | Actual Result | Status |
| --------- | --------------- | ------------- | ------ |
| On Click  | Sort orders     | As expected   | Pass   |

**Filter Button: V1.0**

| Test Data | Expected Result                   | Actual Result | Status |
| --------- | --------------------------------- | ------------- | ------ |
| On Click  | Open filter dialog box for column | As expected   | Pass   |

**Choose Status ComboBox: V1.0**

| Test Data                     | Expected Result                   | Actual Result | Status |
| ----------------------------- | --------------------------------- | ------------- | ------ |
| On Click                      | Display status options            | As expected   | Pass   |
| On Select (multiple selected) | Update status for selected orders | As expected   | Pass   |
| On Select (single selected)   | Update status for the order       | As expected   | Pass   |
| On Select (no selected)       | No action                         | As expected   | Pass   |

### Filter Dialog Box

![Filter dialog box](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/filter-dialog-1.png)
![Filter dialog box](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/filter-dialog-2.png)

#### Rules:

1. Clicking opens the filter dialog box.
2. Allows filtering of orders based on input.
3. All columns support filtering using boolean conditions.
4. Users can apply multiple filters simultaneously.

#### Test Cases:

**Search Bar: V1.0**

| Test Data | Expected Result | Actual Result | Status |
| --------- | --------------- | ------------- | ------ |
| On Type   | Filter orders   | As expected   | Pass   |

**Boolean Operations: V1.0**

| Test Data | Expected Result | Actual Result | Status |
| --------- | --------------- | ------------- | ------ |
| On Select | Filter orders   | As expected   | Pass   |

**Multiple Filters: V1.0**

| Test Data     | Expected Result            | Actual Result | Status |
| ------------- | -------------------------- | ------------- | ------ |
| Apply Filters | Combine all active filters | As expected   | Pass   |

### History Page

![History page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/manager-history-page.png)

#### Rules:

1. Clicking individual columns should sort the history.
2. Clicking filter button should open filter dialog box.

#### Test Cases:

**Column Sorting: V1.0**

| Test Data | Expected Result | Actual Result | Status |
| --------- | --------------- | ------------- | ------ |
| On Click  | Sort history    | As expected   | Pass   |

**Filter Button: V1.0**

| Test Data | Expected Result                   | Actual Result | Status |
| --------- | --------------------------------- | ------------- | ------ |
| On Click  | Open filter dialog box for column | As expected   | Pass   |

### Menu Page

![Menu page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/manager-menu-page.png)

#### Rules:

1. Clicking individual columns should sort the menu.
2. Clicking filter button should open filter dialog box.
3. Clicking Make Out of Stock button should set the item out of stock.
4. Clicking Make In Stock button should set the item in stock.

#### Test Cases:

**Column Sorting: V1.0**

| Test Data | Expected Result | Actual Result | Status |
| --------- | --------------- | ------------- | ------ |
| On Click  | Sort menu       | As expected   | Pass   |

**Filter Button: V1.0**

| Test Data | Expected Result                   | Actual Result | Status |
| --------- | --------------------------------- | ------------- | ------ |
| On Click  | Open filter dialog box for column | As expected   | Pass   |

**Make Out of Stock Button: V1.0**

| Test Data                    | Expected Result        | Actual Result | Status |
| ---------------------------- | ---------------------- | ------------- | ------ |
| On Click (multiple selected) | Set items out of stock | As expected   | Pass   |
| On Click (single selected)   | Set item out of stock  | As expected   | Pass   |
| On Click (no selected)       | No action              | As expected   | Pass   |

**Make In Stock Button: V1.0**

| Test Data                    | Expected Result    | Actual Result | Status |
| ---------------------------- | ------------------ | ------------- | ------ |
| On Click (multiple selected) | Set items in stock | As expected   | Pass   |
| On Click (single selected)   | Set item in stock  | As expected   | Pass   |
| On Click (no selected)       | No action          | As expected   | Pass   |

### Accounts Page

![Accounts page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/admin-accounts-page.png)

#### Rules:

1.  Username must be unique and cannot be empty
2.  Password is required for all accounts
3.  Account type must be either 'admin' or 'manager'
4.  Manager accounts must have a valid branch ID
5.  Admin accounts must not have a branch ID
6.  ID field cannot be edited
7.  Clicking column headers sorts the data
8.  Add button creates new entry in edit mode
9.  Delete button removes selected account
10. Edit button enables editing of selected account
11. Refresh button updates the table data
12. Done button saves changes
13. Cancel button discards changes
14. System must maintain at least one admin account

#### Test Cases:

**Sort Functionality: V1.0**

| Test Data                | Expected Result                                   | Actual Result | Status |
| ------------------------ | ------------------------------------------------- | ------------- | ------ |
| Click ID column          | Sort accounts by ID in ascending/descending order | As expected   | Pass   |
| Click Username column    | Sort accounts by username alphabetically          | As expected   | Pass   |
| Click AccountType column | Sort accounts by account type                     | As expected   | Pass   |
| Click CreatedAt column   | Sort accounts by creation date                    | As expected   | Pass   |
| Click BranchId column    | Sort accounts by branch ID                        | As expected   | Pass   |

**Add Account Functionality: V1.0**

| Test Data                        | Expected Result                             | Actual Result | Status |
| -------------------------------- | ------------------------------------------- | ------------- | ------ |
| Click Add button                 | Open new entry form with editable fields    | As expected   | Pass   |
| Submit without username          | Show "Username is required" error           | As expected   | Pass   |
| Submit without password          | Show "Password is required" error           | As expected   | Pass   |
| Submit without account type      | Show "Account type is required" error       | As expected   | Pass   |
| Submit duplicate username        | Show "Username already exists" error        | As expected   | Pass   |
| Submit manager without branch ID | Show "Branch ID required for manager" error | As expected   | Pass   |
| Submit admin with branch ID      | Ignore branch ID and create admin account   | As expected   | Pass   |
| Submit valid manager account     | Create new manager account successfully     | As expected   | Pass   |
| Submit valid admin account       | Create new admin account successfully       | As expected   | Pass   |

**Edit Account Functionality: V1.0**

| Test Data                                         | Expected Result                             | Actual Result | Status |
| ------------------------------------------------- | ------------------------------------------- | ------------- | ------ |
| Click Edit button                                 | Enable editing of selected account          | As expected   | Pass   |
| Try to edit ID                                    | ID field remains uneditable                 | As expected   | Pass   |
| Change username to existing                       | Show "Username already exists" error        | As expected   | Pass   |
| Change account type admin->manager without branch | Show "Branch ID required" error             | As expected   | Pass   |
| Change account type manager->admin with branch    | Clear branch ID automatically               | As expected   | Pass   |
| Submit valid changes                              | Save changes successfully                   | As expected   | Pass   |
| Click Cancel                                      | Discard changes and restore original values | As expected   | Pass   |

**Delete Functionality: V1.0**

| Test Data                      | Expected Result              | Actual Result | Status |
| ------------------------------ | ---------------------------- | ------------- | ------ |
| Click Delete without selection | Do nothing                   | As expected   | Pass   |
| Delete admin account           | Remove account from database | As expected   | Pass   |
| Delete manager account         | Remove account from database | As expected   | Pass   |

**Refresh Functionality: V1.0**

| Test Data     | Expected Result                             | Actual Result | Status |
| ------------- | ------------------------------------------- | ------------- | ------ |
| Click Refresh | Update table with latest data from database | As expected   | Pass   |

**Data Validation: V1.0**

| Test Data                    | Expected Result                   | Actual Result | Status |
| ---------------------------- | --------------------------------- | ------------- | ------ |
| Enter numbers in branch ID   | Accept valid input                | As expected   | Pass   |
| Enter text in branch ID      | Reject invalid input              | As expected   | Pass   |
| Enter negative branch ID     | Reject invalid input              | As expected   | Pass   |
| Select invalid account type  | Show "Invalid account type" error | As expected   | Pass   |
| Enter non-existent branch ID | Show "Branch not found" error     | As expected   | Pass   |

### Branches Page

![Branches page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/admin-branches-page.png)

#### Rules:

1. Branch name cannot be empty
2. Branch ID is auto-generated and cannot be edited
3. Clicking column headers sorts the data
4. Add button creates new entry in edit mode
5. Delete button removes selected branch
6. Edit button enables editing of selected branch
7. Refresh button updates the table data
8. Done button saves changes
9. Cancel button discards changes
10. Branch cannot be deleted if it has associated managers

#### Test Cases:

**Sort Functionality: V1.0**

| Test Data         | Expected Result                                   | Actual Result | Status |
| ----------------- | ------------------------------------------------- | ------------- | ------ |
| Click ID column   | Sort branches by ID in ascending/descending order | As expected   | Pass   |
| Click Name column | Sort branches by name alphabetically              | As expected   | Pass   |

**Add Branch Functionality: V1.0**

| Test Data           | Expected Result                          | Actual Result | Status |
| ------------------- | ---------------------------------------- | ------------- | ------ |
| Click Add button    | Open new entry form with editable fields | As expected   | Pass   |
| Submit without name | Show "Name is required" error            | As expected   | Pass   |
| Submit empty name   | Show "Name cannot be empty" error        | As expected   | Pass   |
| Submit valid branch | Create new branch successfully           | As expected   | Pass   |

**Edit Branch Functionality: V1.0**

| Test Data              | Expected Result                             | Actual Result | Status |
| ---------------------- | ------------------------------------------- | ------------- | ------ |
| Click Edit button      | Enable editing of selected branch           | As expected   | Pass   |
| Try to edit ID         | ID field remains uneditable                 | As expected   | Pass   |
| Submit with empty name | Show "Name cannot be empty" error           | As expected   | Pass   |
| Submit valid changes   | Save changes successfully                   | As expected   | Pass   |
| Click Cancel           | Discard changes and restore original values | As expected   | Pass   |

**Delete Functionality: V1.0**

| Test Data                      | Expected Result                           | Actual Result | Status |
| ------------------------------ | ----------------------------------------- | ------------- | ------ |
| Click Delete without selection | Do nothing                                | As expected   | Pass   |
| Delete branch with no managers | Remove branch from database               | As expected   | Pass   |
| Delete branch with managers    | Show "Branch has assigned managers" error | As expected   | Pass   |

**Refresh Functionality: V1.0**

| Test Data     | Expected Result                             | Actual Result | Status |
| ------------- | ------------------------------------------- | ------------- | ------ |
| Click Refresh | Update table with latest data from database | As expected   | Pass   |

**Data Validation: V1.0**

| Test Data                | Expected Result                  | Actual Result | Status |
| ------------------------ | -------------------------------- | ------------- | ------ |
| Enter special characters | Accept valid input               | As expected   | Pass   |
| Enter very long name     | Truncate or show length error    | As expected   | Pass   |
| Enter whitespace only    | Show "Invalid name format" error | As expected   | Pass   |

### Sitting Tables Page

![Sitting tables page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/admin-sitting-tables-page.png)

#### Rules:

1. Table ID is auto-generated and cannot be edited
2. Each table must be associated with a valid branch
3. Clicking column headers sorts the data
4. Add button creates new entry in edit mode
5. Delete button removes selected table
6. Edit button enables editing of selected table
7. Refresh button updates the table data
8. Done button saves changes
9. Cancel button discards changes
10. Tables are automatically deleted when their branch is deleted (cascade)

#### Test Cases:

**Sort Functionality: V1.0**

| Test Data              | Expected Result                                 | Actual Result | Status |
| ---------------------- | ----------------------------------------------- | ------------- | ------ |
| Click ID column        | Sort tables by ID in ascending/descending order | As expected   | Pass   |
| Click Branch ID column | Sort tables by branch ID                        | As expected   | Pass   |

**Add Table Functionality: V1.0**

| Test Data                  | Expected Result                          | Actual Result | Status |
| -------------------------- | ---------------------------------------- | ------------- | ------ |
| Click Add button           | Open new entry form with editable fields | As expected   | Pass   |
| Submit without branch ID   | Show "Branch ID is required" error       | As expected   | Pass   |
| Submit invalid branch ID   | Show "Invalid branch ID" error           | As expected   | Pass   |
| Submit non-existent branch | Show "Branch not found" error            | As expected   | Pass   |
| Submit valid table data    | Create new table successfully            | As expected   | Pass   |

**Edit Table Functionality: V1.0**

| Test Data                     | Expected Result                             | Actual Result | Status |
| ----------------------------- | ------------------------------------------- | ------------- | ------ |
| Click Edit button             | Enable editing of selected table            | As expected   | Pass   |
| Try to edit ID                | ID field remains uneditable                 | As expected   | Pass   |
| Change to invalid branch ID   | Show "Invalid branch ID" error              | As expected   | Pass   |
| Change to non-existent branch | Show "Branch not found" error               | As expected   | Pass   |
| Submit valid changes          | Save changes successfully                   | As expected   | Pass   |
| Click Cancel                  | Discard changes and restore original values | As expected   | Pass   |

**Delete Functionality: V1.0**

| Test Data                      | Expected Result                  | Actual Result | Status |
| ------------------------------ | -------------------------------- | ------------- | ------ |
| Click Delete without selection | Do nothing                       | As expected   | Pass   |
| Delete table                   | Remove table from database       | As expected   | Pass   |
| Delete branch                  | Cascade delete associated tables | As expected   | Pass   |

**Refresh Functionality: V1.0**

| Test Data     | Expected Result                             | Actual Result | Status |
| ------------- | ------------------------------------------- | ------------- | ------ |
| Click Refresh | Update table with latest data from database | As expected   | Pass   |

**Data Validation: V1.0**

| Test Data                | Expected Result                | Actual Result | Status |
| ------------------------ | ------------------------------ | ------------- | ------ |
| Enter text in branch ID  | Show "Invalid branch ID" error | As expected   | Pass   |
| Enter negative branch ID | Show "Invalid branch ID" error | As expected   | Pass   |
| Enter zero branch ID     | Show "Invalid branch ID" error | As expected   | Pass   |
| Enter decimal branch ID  | Show "Invalid branch ID" error | As expected   | Pass   |

### Products Page

![Products page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/admin-products-page.png)

#### Rules:

1. Product ID is auto-generated and cannot be edited
2. Product name is required and cannot be empty
3. Category is required and cannot be empty
4. Price must be a valid decimal number with 2 decimal places
5. Discount percentage must be between 0 and 100
6. Estimated time must be a positive integer
7. Creation timestamp is auto-generated
8. Image URL must be a valid URL format
9. Clicking column headers sorts the data
10. Add button creates new entry in edit mode
11. Delete button removes selected product
12. Edit button enables editing of selected product
13. Refresh button updates the table data
14. Done button saves changes
15. Cancel button discards changes

#### Test Cases:

**Sort Functionality: V1.0**

| Test Data               | Expected Result                                   | Actual Result | Status |
| ----------------------- | ------------------------------------------------- | ------------- | ------ |
| Click ID column         | Sort products by ID in ascending/descending order | As expected   | Pass   |
| Click Name column       | Sort products by name alphabetically              | As expected   | Pass   |
| Click Price column      | Sort products by price                            | As expected   | Pass   |
| Click Category column   | Sort products by category                         | As expected   | Pass   |
| Click Created At column | Sort products by creation date                    | As expected   | Pass   |

**Add Product Functionality: V1.0**

| Test Data                 | Expected Result                          | Actual Result | Status |
| ------------------------- | ---------------------------------------- | ------------- | ------ |
| Click Add button          | Open new entry form with editable fields | As expected   | Pass   |
| Submit without name       | Show "Name is required" error            | As expected   | Pass   |
| Submit without category   | Show "Category is required" error        | As expected   | Pass   |
| Submit invalid price      | Show "Invalid price format" error        | As expected   | Pass   |
| Submit invalid discount   | Show "Invalid discount percentage" error | As expected   | Pass   |
| Submit invalid image URL  | Show "Invalid URL format" error          | As expected   | Pass   |
| Submit negative time      | Show "Invalid estimated time" error      | As expected   | Pass   |
| Submit valid product data | Create new product successfully          | As expected   | Pass   |

**Edit Product Functionality: V1.0**

| Test Data                  | Expected Result                             | Actual Result | Status |
| -------------------------- | ------------------------------------------- | ------------- | ------ |
| Click Edit button          | Enable editing of selected product          | As expected   | Pass   |
| Try to edit ID             | ID field remains uneditable                 | As expected   | Pass   |
| Try to edit creation date  | Creation date field remains uneditable      | As expected   | Pass   |
| Change to invalid price    | Show "Invalid price format" error           | As expected   | Pass   |
| Change to invalid discount | Show "Invalid discount percentage" error    | As expected   | Pass   |
| Submit valid changes       | Save changes successfully                   | As expected   | Pass   |
| Click Cancel               | Discard changes and restore original values | As expected   | Pass   |

**Delete Functionality: V1.0**

| Test Data                      | Expected Result              | Actual Result | Status |
| ------------------------------ | ---------------------------- | ------------- | ------ |
| Click Delete without selection | Do nothing                   | As expected   | Pass   |
| Delete product                 | Remove product from database | As expected   | Pass   |

**Refresh Functionality: V1.0**

| Test Data     | Expected Result                             | Actual Result | Status |
| ------------- | ------------------------------------------- | ------------- | ------ |
| Click Refresh | Update table with latest data from database | As expected   | Pass   |

**Data Validation: V1.0**

| Test Data                     | Expected Result                        | Actual Result | Status |
| ----------------------------- | -------------------------------------- | ------------- | ------ |
| Enter negative price          | Show "Price must be positive" error    | As expected   | Pass   |
| Enter text in price field     | Show "Invalid price format" error      | As expected   | Pass   |
| Enter negative estimated time | Show "Time must be positive" error     | As expected   | Pass   |
| Enter decimal estimated time  | Show "Time must be whole number" error | As expected   | Pass   |
| Enter malformed image URL     | Show "Invalid URL format" error        | As expected   | Pass   |
| Enter empty required fields   | Show appropriate required field errors | As expected   | Pass   |

### Deals Page

![Deals page](https://raw.githubusercontent.com/abdbbdii/Automated-Menu-Ordering-System/refs/heads/main/screenshots/admin-deals-page.png)

#### Rules:

1. Deal ID is auto-generated and cannot be edited
2. Deal name is required and cannot be empty
3. Price must be a valid decimal number with 2 decimal places
4. Image URL must be a valid URL format
5. Clicking column headers sorts the data
6. Add button creates new entry in edit mode
7. Delete button removes selected deal
8. Edit button enables editing of selected deal
9. Refresh button updates the table data
10. Done button saves changes
11. Cancel button discards changes

#### Test Cases:

**Sort Functionality: V1.0**

| Test Data          | Expected Result                                | Actual Result | Status |
| ------------------ | ---------------------------------------------- | ------------- | ------ |
| Click ID column    | Sort deals by ID in ascending/descending order | As expected   | Pass   |
| Click Name column  | Sort deals by name alphabetically              | As expected   | Pass   |
| Click Price column | Sort deals by price                            | As expected   | Pass   |

**Add Deal Functionality: V1.0**

| Test Data                | Expected Result                          | Actual Result | Status |
| ------------------------ | ---------------------------------------- | ------------- | ------ |
| Click Add button         | Open new entry form with editable fields | As expected   | Pass   |
| Submit without name      | Show "Name is required" error            | As expected   | Pass   |
| Submit invalid price     | Show "Invalid price format" error        | As expected   | Pass   |
| Submit invalid image URL | Show "Invalid URL format" error          | As expected   | Pass   |
| Submit valid deal data   | Create new deal successfully             | As expected   | Pass   |

**Edit Deal Functionality: V1.0**

| Test Data               | Expected Result                             | Actual Result | Status |
| ----------------------- | ------------------------------------------- | ------------- | ------ |
| Click Edit button       | Enable editing of selected deal             | As expected   | Pass   |
| Try to edit ID          | ID field remains uneditable                 | As expected   | Pass   |
| Change to invalid price | Show "Invalid price format" error           | As expected   | Pass   |
| Submit empty name       | Show "Name is required" error               | As expected   | Pass   |
| Submit valid changes    | Save changes successfully                   | As expected   | Pass   |
| Click Cancel            | Discard changes and restore original values | As expected   | Pass   |

**Delete Functionality: V1.0**

| Test Data                      | Expected Result           | Actual Result | Status |
| ------------------------------ | ------------------------- | ------------- | ------ |
| Click Delete without selection | Do nothing                | As expected   | Pass   |
| Delete deal                    | Remove deal from database | As expected   | Pass   |

**Refresh Functionality: V1.0**

| Test Data     | Expected Result                             | Actual Result | Status |
| ------------- | ------------------------------------------- | ------------- | ------ |
| Click Refresh | Update table with latest data from database | As expected   | Pass   |

**Data Validation: V1.0**

| Test Data                 | Expected Result                     | Actual Result | Status |
| ------------------------- | ----------------------------------- | ------------- | ------ |
| Enter negative price      | Show "Price must be positive" error | As expected   | Pass   |
| Enter text in price field | Show "Invalid price format" error   | As expected   | Pass   |
| Enter whitespace name     | Show "Invalid name format" error    | As expected   | Pass   |
| Submit empty description  | Accept empty description            | As expected   | Pass   |

## Integration Testing

### Sign In

| Test Case Description            | Expected Result                  | Actual Result | Status |
| -------------------------------- | -------------------------------- | ------------- | ------ |
| Sign in as Admin                 | Redirect to Admin Dashboard      | As expected   | Pass   |
| Sign in as Manager               | Redirect to Manager Dashboard    | As expected   | Pass   |
| Sign in as Customer              | Redirect to Customer Dashboard   | As expected   | Pass   |
| Sign in with invalid credentials | Show "Invalid credentials" error | As expected   | Pass   |

### Sign Out

| Test Case Description | Expected Result          | Actual Result | Status |
| --------------------- | ------------------------ | ------------- | ------ |
| Sign out as Admin     | Redirect to Sign In page | As expected   | Pass   |
| Sign out as Manager   | Redirect to Sign In page | As expected   | Pass   |
| Sign out as Customer  | Show Sign Out dialog     | As expected   | Pass   |

### Add to Cart

| Test Case Description                | Expected Result            | Actual Result | Status |
| ------------------------------------ | -------------------------- | ------------- | ------ |
| Add item to cart                     | Item added to cart         | As expected   | Pass   |
| Customise order while adding to cart | Show customisation options | As expected   | Pass   |

### Place Order

| Test Case Description | Expected Result | Actual Result | Status |
| --------------------- | --------------- | ------------- | ------ |
| Place order           | Order placed    | As expected   | Pass   |

### Rate Item

| Test Case Description | Expected Result | Actual Result | Status |
| --------------------- | --------------- | ------------- | ------ |
| Rate item             | Item rated      | As expected   | Pass   |

### Settings

| Test Case Description | Expected Result      | Actual Result | Status |
| --------------------- | -------------------- | ------------- | ------ |
| Change theme          | Theme changed        | As expected   | Pass   |
| Sign out              | Show Sign Out dialog | As expected   | Pass   |

### Navigation

| Test Case Description | Expected Result             | Actual Result | Status |
| --------------------- | --------------------------- | ------------- | ------ |
| Open navigation pane  | Navigation pane opened      | As expected   | Pass   |
| Go back               | Go back to previous page    | As expected   | Pass   |
| Navigate to page      | Navigate to respective page | As expected   | Pass   |

### Manage Orders

| Test Case Description | Expected Result | Actual Result | Status |
| --------------------- | --------------- | ------------- | ------ |
| Sort and filter       | Sort and filter | As expected   | Pass   |
| Set status            | Status updated  | As expected   | Pass   |

### Manage History

| Test Case Description | Expected Result | Actual Result | Status |
| --------------------- | --------------- | ------------- | ------ |
| Sort and filter       | Sort and filter | As expected   | Pass   |

### Manage Menu

| Test Case Description | Expected Result            | Actual Result | Status |
| --------------------- | -------------------------- | ------------- | ------ |
| Sort and filter       | Sort and filter            | As expected   | Pass   |
| Chnage availability   | Item Available/Unavailable | As expected   | Pass   |

### CRUD Operations on Accounts

| Test Case Description  | Expected Result | Actual Result | Status |
| ---------------------- | --------------- | ------------- | ------ |
| Sort and filter        | Sort and filter | As expected   | Pass   |
| Add new account        | Account created | As expected   | Pass   |
| Add duplicate account  | Show error      | As expected   | Pass   |
| Add invalid account    | Show error      | As expected   | Pass   |
| Edit account           | Account updated | As expected   | Pass   |
| Edit duplicate account | Show error      | As expected   | Pass   |
| Edit invalid account   | Show error      | As expected   | Pass   |
| Delete account         | Account deleted | As expected   | Pass   |

### CRUD Operations on Branches

| Test Case Description | Expected Result | Actual Result | Status |
| --------------------- | --------------- | ------------- | ------ |
| Sort and filter       | Sort and filter | As expected   | Pass   |
| Add new branch        | Branch created  | As expected   | Pass   |
| Add duplicate branch  | Show error      | As expected   | Pass   |
| Add invalid branch    | Show error      | As expected   | Pass   |
| Edit branch           | Branch updated  | As expected   | Pass   |
| Edit duplicate branch | Show error      | As expected   | Pass   |
| Edit invalid branch   | Show error      | As expected   | Pass   |
| Delete branch         | Branch deleted  | As expected   | Pass   |

### CRUD Operations on Tables

| Test Case Description | Expected Result | Actual Result | Status |
| --------------------- | --------------- | ------------- | ------ |
| Sort and filter       | Sort and filter | As expected   | Pass   |
| Add new table         | Table created   | As expected   | Pass   |
| Add duplicate table   | Show error      | As expected   | Pass   |
| Add invalid table     | Show error      | As expected   | Pass   |
| Edit table            | Table updated   | As expected   | Pass   |
| Edit duplicate table  | Show error      | As expected   | Pass   |
| Edit invalid table    | Show error      | As expected   | Pass   |
| Delete table          | Table deleted   | As expected   | Pass   |

### CRUD Operations on Products

| Test Case Description  | Expected Result | Actual Result | Status |
| ---------------------- | --------------- | ------------- | ------ |
| Sort and filter        | Sort and filter | As expected   | Pass   |
| Add new product        | Product created | As expected   | Pass   |
| Add duplicate product  | Show error      | As expected   | Pass   |
| Add invalid product    | Show error      | As expected   | Pass   |
| Edit product           | Product updated | As expected   | Pass   |
| Edit duplicate product | Show error      | As expected   | Pass   |
| Edit invalid product   | Show error      | As expected   | Pass   |
| Delete product         | Product deleted | As expected   | Pass   |

### CRUD Operations on Deals

| Test Case Description | Expected Result | Actual Result | Status |
| --------------------- | --------------- | ------------- | ------ |
| Sort and filter       | Sort and filter | As expected   | Pass   |
| Add new deal          | Deal created    | As expected   | Pass   |
| Add duplicate deal    | Show error      | As expected   | Pass   |
| Add invalid deal      | Show error      | As expected   | Pass   |
| Edit deal             | Deal updated    | As expected   | Pass   |
| Edit duplicate deal   | Show error      | As expected   | Pass   |
| Edit invalid deal     | Show error      | As expected   | Pass   |
| Delete deal           | Deal deleted    | As expected   | Pass   |

## System Testing

### Sign In

<table>
  <tr>
    <td colspan="1"><strong>Test Case ID</strong></td>
    <td colspan="1"><strong>LOGIN_SYS_001</strong></td>
    <td colspan="2">Test Case Description</td>
    <td colspan="3">Test the Login Functionality in the system</td>
  </tr>
  <tr>
    <td colspan="1">Created By</td>
    <td colspan="1">Abdul Rahman</td>
    <td colspan="1">Reviewed By</td>
    <td colspan="1">Dr. Zeeshan</td>
    <td colspan="1">Version</td>
    <td colspan="2">V0.1</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>QA Tester’s Log</strong></td>
    <td colspan="5">Review comments from Dr. Zeeshan incorporated in version 1.0</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1">Tester’s Name</td>
    <td colspan="1">Abdul Rahman</td>
    <td colspan="1">Date Tested</td>
    <td colspan="1">17-Nov-2024</td>
    <td colspan="1">Status</td>
    <td colspan="2">Pass</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1"><strong>Sr. #</strong></td>
    <td colspan="2"><strong>Prerequisite</strong></td>
    <td colspan="1" rowspan="4"></td>
    <td colspan="1"><strong>Sr. #</strong></td>
    <td colspan="2"><strong>Test Data</strong></td>
  </tr>
  <tr>
    <td colspan="1">1</td>
    <td colspan="2">Have internet Connection</td>
    <td colspan="1">1</td>
    <td colspan="2">Username = manager</td>
  </tr>
  <tr>
    <td colspan="1">2</td>
    <td colspan="2">Have windows 11</td>
    <td colspan="1">2</td>
    <td colspan="2">Username = manager</td>
  </tr>
  <tr>
    <td colspan="1"></td>
    <td colspan="2"></td>
    <td colspan="1">3</td>
    <td colspan="2">Password = password</td>
  </tr>
    <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>Test Scenario</strong></td>
    <td colspan="5">Verify user able to login with valid credentials</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
    <tr>
        <td colspan="1"><strong>Step #</strong></td>
        <td colspan="2"><strong>Step Details</strong></td>
        <td colspan="2"><strong>Expected Results</strong></td>
        <td colspan="1"><strong>Actual Results</strong></td>
        <td colspan="1"><strong>Status</strong></td>
    </tr>
    <tr>
        <td colspan="1">1</td>
        <td colspan="2">Open the application</td>
        <td colspan="2">Application should open</td>
        <td colspan="1">As Expected</td>
        <td colspan="1">Pass</td>
    </tr>
    <tr>
        <td colspan="1">2</td>
        <td colspan="2">Select the manager from the dropdown</td>
        <td colspan="2">Manager should be selected</td>
        <td colspan="1">As Expected</td>
        <td colspan="1">Pass</td>
    </tr>
    <tr>
        <td colspan="1">3</td>
        <td colspan="2">Enter the password</td>
        <td colspan="2">Password should be entered</td>
        <td colspan="1">As Expected</td>
        <td colspan="1">Pass</td>
    </tr>
    <tr>
        <td colspan="1">4</td>
        <td colspan="2">Click on the login button</td>
        <td colspan="2">User should be logged in</td>
        <td colspan="1">As Expected</td>
        <td colspan="1">Pass</td>
    </tr>
</table>

### Sign Out

<table>
  <tr>
    <td colspan="1"><strong>Test Case ID</strong></td>
    <td colspan="1"><strong>LOGOUT_SYS_001</strong></td>
    <td colspan="2">Test Case Description</td>
    <td colspan="3">Test the Sign Out Functionality in the system</td>
  </tr>
  <tr>
    <td colspan="1">Created By</td>
    <td colspan="1">Abdul Rahman</td>
    <td colspan="1">Reviewed By</td>
    <td colspan="1">Dr. Zeeshan</td>
    <td colspan="1">Version</td>
    <td colspan="2">V0.1</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>QA Tester’s Log</strong></td>
    <td colspan="5">Review comments from Dr. Zeeshan incorporated in version 1.0</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1">Tester’s Name</td>
    <td colspan="1">Abdul Rahman</td>
    <td colspan="1">Date Tested</td>
    <td colspan="1">21-Dec-2024</td>
    <td colspan="1">Status</td>
    <td colspan="2">Pass</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1"><strong>Sr. #</strong></td>
    <td colspan="2"><strong>Prerequisite</strong></td>
    <td colspan="1" rowspan="5"></td>
    <td colspan="1"><strong>Sr. #</strong></td>
    <td colspan="2"><strong>Test Data</strong></td>
  </tr>
  <tr>
    <td colspan="1">1</td>
    <td colspan="2">User should be logged into the system</td>
    <td colspan="1">1</td>
    <td colspan="2">Admin Username = admin</td>
  </tr>
  <tr>
    <td colspan="1">2</td>
    <td colspan="2">User should have access to the settings page</td>
    <td colspan="1">2</td>
    <td colspan="2">Admin Password = password</td>
  </tr>
  <tr>
    <td colspan="1"></td>
    <td colspan="2"></td>
    <td colspan="1">3</td>
    <td colspan="2">Manager Username = manager</td>
  </tr>
  <tr>
    <td colspan="1"></td>
    <td colspan="2"></td>
    <td colspan="1">4</td>
    <td colspan="2">Manager Password = password</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>Test Scenario</strong></td>
    <td colspan="5">Verify the user is able to sign out successfully under different roles</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1"><strong>Step #</strong></td>
    <td colspan="2"><strong>Step Details</strong></td>
    <td colspan="2"><strong>Expected Results</strong></td>
    <td colspan="1"><strong>Actual Results</strong></td>
    <td colspan="1"><strong>Status</strong></td>
  </tr>
  <tr>
    <td colspan="1">1</td>
    <td colspan="2">Open the application</td>
    <td colspan="2">Application should open</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">2</td>
    <td colspan="2">Navigate to the Settings page</td>
    <td colspan="2">Settings page should load</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">3</td>
    <td colspan="2">Click on the "Sign Out" button (Manager)</td>
    <td colspan="2">User should be redirected to the Sign In page</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
    <tr>
    <td colspan="1">4</td>
    <td colspan="2">Click on the "Sign Out" button (Admin)</td>
    <td colspan="2">User should be redirected to the Sign In page</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">5</td>
    <td colspan="2">Click on the "Sign Out" button (Customer)</td>
    <td colspan="2">A confirmation dialog should appear</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">6</td>
    <td colspan="2">Confirm sign-out in the dialog box</td>
    <td colspan="2">User should be signed out and redirected to the Sign In page</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
</table>

### Add to Cart

<table>
  <tr>
    <td colspan="1"><strong>Test Case ID</strong></td>
    <td colspan="1"><strong>ATC_SYS_001</strong></td>
    <td colspan="2">Test Case Description</td>
    <td colspan="3">Test the Add to Cart Functionality in the system</td>
  </tr>
  <tr>
    <td colspan="1">Created By</td>
    <td colspan="1">Abdul Rahman</td>
    <td colspan="1">Reviewed By</td>
    <td colspan="1">Dr. Zeeshan</td>
    <td colspan="1">Version</td>
    <td colspan="2">V1.0</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>QA Tester’s Log</strong></td>
    <td colspan="5">Review comments from Dr. Zeeshan incorporated in version 1.0</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1">Tester’s Name</td>
    <td colspan="1">Abdul Rahman</td>
    <td colspan="1">Date Tested</td>
    <td colspan="1">20-Nov-2024</td>
    <td colspan="1">Status</td>
    <td colspan="2">Pass</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1"><strong>Sr. #</strong></td>
    <td colspan="2"><strong>Prerequisite</strong></td>
    <td colspan="1" rowspan="4"></td>
    <td colspan="1"><strong>Sr. #</strong></td>
    <td colspan="2"><strong>Test Data</strong></td>
  </tr>
  <tr>
    <td colspan="1">1</td>
    <td colspan="2">User should be logged into the system</td>
    <td colspan="1">1</td>
    <td colspan="2">Item ID = 11 (Pizza)</td>
  </tr>
  <tr>
    <td colspan="1">2</td>
    <td colspan="2">Item should be available in stock</td>
    <td colspan="1">2</td>
    <td colspan="2">Quantity = 2</td>
  </tr>
  <tr>
    <td colspan="1"></td>
    <td colspan="2"></td>
    <td colspan="1">3</td>
    <td colspan="2">Size = Medium</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>Test Scenario</strong></td>
    <td colspan="5">Verify the user is able to add items to the cart successfully with valid inputs</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
      <td colspan="1"><strong>Step #</strong></td>
      <td colspan="2"><strong>Step Details</strong></td>
      <td colspan="2"><strong>Expected Results</strong></td>
      <td colspan="1"><strong>Actual Results</strong></td>
      <td colspan="1"><strong>Status</strong></td>
  </tr>
  <tr>
      <td colspan="1">1</td>
      <td colspan="2">Navigate to the product listing page</td>
      <td colspan="2">Product listing page should open</td>
      <td colspan="1">As Expected</td>
      <td colspan="1">Pass</td>
  </tr>
  <tr>
      <td colspan="1">2</td>
      <td colspan="2">Select an item (Pizza)</td>
      <td colspan="2">Item details should load</td>
      <td colspan="1">As Expected</td>
      <td colspan="1">Pass</td>
  </tr>
  <tr>
      <td colspan="1">3</td>
      <td colspan="2">Select size (Medium)</td>
      <td colspan="2">Size should be selected</td>
      <td colspan="1">As Expected</td>
      <td colspan="1">Pass</td>
  </tr>
  <tr>
      <td colspan="1">4</td>
      <td colspan="2">Enter quantity (2)</td>
      <td colspan="2">Quantity should be validated and accepted</td>
      <td colspan="1">As Expected</td>
      <td colspan="1">Pass</td>
  </tr>
  <tr>
      <td colspan="1">5</td>
      <td colspan="2">Click "Add to Cart" button</td>
      <td colspan="2">Item should be added to the cart successfully</td>
      <td colspan="1">As Expected</td>
      <td colspan="1">Pass</td>
  </tr>
</table>

### Admin Panel

<table>
  <tr>
    <td colspan="1"><strong>Test Case ID</strong></td>
    <td colspan="1"><strong>ADMIN_SYS_001</strong></td>
    <td colspan="2">Test Case Description</td>
    <td colspan="3">System Testing for Admin Side</td>
  </tr>
  <tr>
    <td colspan="1">Created By</td>
    <td colspan="1">Abdul Rahman</td>
    <td colspan="1">Reviewed By</td>
    <td colspan="1">Dr. Zeeshan</td>
    <td colspan="1">Version</td>
    <td colspan="2">V1.0</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>QA Tester’s Log</strong></td>
    <td colspan="5">Review comments from Dr. Zeeshan incorporated in version 1.0</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1">Tester’s Name</td>
    <td colspan="1">Abdul Rahman</td>
    <td colspan="1">Date Tested</td>
    <td colspan="1">21-Dec-2024</td>
    <td colspan="1">Status</td>
    <td colspan="2">Pass</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1"><strong>Sr. #</strong></td>
    <td colspan="2"><strong>Prerequisite</strong></td>
    <td colspan="1" rowspan="3"></td>
    <td colspan="1"><strong>Sr. #</strong></td>
    <td colspan="2"><strong>Test Data</strong></td>
  </tr>
  <tr>
    <td colspan="1">1</td>
    <td colspan="2">User should be logged into the system</td>
    <td colspan="1">1</td>
    <td colspan="2">Admin Username = admin</td>
  </tr>
    <tr>
        <td colspan="1">2</td>
        <td colspan="2">User should have access to the Admin Panel</td>
        <td colspan="1">2</td>
        <td colspan="2">Admin Password = password</td>
    </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="2"><strong>Test Scenario</strong></td>
    <td colspan="5">Validate the integrated functionalities of all CRUD operations (Accounts, Branches, Tables, Products, and Deals)</td>
  </tr>
  <tr>
    <td colspan="7" style="height: 20px;"></td>
  </tr>
  <tr>
    <td colspan="1"><strong>Step #</strong></td>
    <td colspan="2"><strong>Step Details</strong></td>
    <td colspan="2"><strong>Expected Results</strong></td>
    <td colspan="1"><strong>Actual Results</strong></td>
    <td colspan="1"><strong>Status</strong></td>
  </tr>
  <tr>
    <td colspan="1">1</td>
    <td colspan="2">Navigate to the Admin Panel</td>
    <td colspan="2">Admin Panel should load successfully</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">2</td>
    <td colspan="2">Perform CRUD operations on Accounts (Add, Edit, Delete, Sort, Filter)</td>
    <td colspan="2">All operations should function correctly</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">3</td>
    <td colspan="2">Perform CRUD operations on Branches (Add, Edit, Delete, Sort, Filter)</td>
    <td colspan="2">All operations should function correctly</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">4</td>
    <td colspan="2">Perform CRUD operations on Tables (Add, Edit, Delete, Sort, Filter)</td>
    <td colspan="2">All operations should function correctly</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">5</td>
    <td colspan="2">Perform CRUD operations on Products (Add, Edit, Delete, Sort, Filter)</td>
    <td colspan="2">All operations should function correctly</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">6</td>
    <td colspan="2">Perform CRUD operations on Deals (Add, Edit, Delete, Sort, Filter)</td>
    <td colspan="2">All operations should function correctly</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">7</td>
    <td colspan="2">Validate data integrity across Accounts, Branches, Tables, Products, and Deals</td>
    <td colspan="2">Data should remain consistent and without errors</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
  <tr>
    <td colspan="1">8</td>
    <td colspan="2">Check the system's response to invalid or duplicate inputs for all CRUD operations</td>
    <td colspan="2">Error messages should be displayed</td>
    <td colspan="1">As Expected</td>
    <td colspan="1">Pass</td>
  </tr>
</table>
