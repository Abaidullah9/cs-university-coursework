@startuml

class Customer {
    - id : INT
    - name : TEXT
    - email : TEXT
    - phone : TEXT
    + BrowseMenu()
    + PlaceOrder()
    + CheckOrderStatus()
    + MakePayment()
    + ProvideFeedback()
}

class Admin {
    - id : INT
    - name : TEXT
    - email : TEXT
    - phone : INT
    + Login()
    + UpdateProduct()
    + UpdateBranch()
    + MakeDiscount()
    + ManageAccounts()
    + CheckReports()
    + AddBranch()
}

class Manager {
    - id : INT
    - name : TEXT
    - email : TEXT
    - phone : INT
    + Login()
    + ViewOrders()
    + UpdateOrders()
    + Shutdown()
}

class Product {
    - id : INT
    - name : TEXT
    - description : TEXT
    - price : DECIMAL
    - imageUrl : TEXT
}

class Order {
    - id : INT
    - customerId : INT
    - branchId : INT
    - total : DECIMAL
}

class Payment {
    - id : INT
    - orderId : INT
    - amount : DECIMAL
    - date : DATE
}

class Feedback {
    - id : INT
    - orderId : INT
    - comments : TEXT
    - rating : INT
}

class Table {
    - tableId : INT
    - branchId : TEXT
}

class Branch {
    - branchId : INT
    - city : TEXT
    - province : TEXT
    - name : TEXT
}

class ProductStatus {
    - orderId : INT
    - productId : INT
    - status : TEXT
}

Admin "1" -- "*" Manager : Manages
Admin "1" -- "*" Branch : Updates
Manager "*" -- "*" Order : Oversees
Customer "1" -- "*" Order : Places
Order "1" -- "*" ProductStatus : Contains
Order "1" -- "*" Payment : Associated
Order "1" -- "1" Feedback : Generates
Branch "1" -- "*" Table : Contains
Table "1" -- "*" Order : Allocates

Customer "1" -- "*" Product : Views
Admin "1" -- "*" Product : Manages
Manager "1" -- "*" Product : Updates

@enduml
