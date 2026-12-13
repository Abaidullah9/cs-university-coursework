@startuml

object customer1 {
    id = 1
    name = "John Doe"
    email = "john.doe@example.com"
    phone = "1234567890"
}

object admin1 {
    id = 1
    name = "Admin User"
    email = "admin@example.com"
    phone = "9876543210"
}

object manager1 {
    id = 1
    name = "Manager User"
    email = "manager@example.com"
    phone = "1122334455"
}

object product1 {
    id = 1
    name = "Burger"
    description = "A tasty burger"
    price = 5.99
    imageUrl = "burger.png"
}

object product2 {
    id = 2
    name = "Pizza"
    description = "A delicious pizza"
    price = 9.99
    imageUrl = "pizza.png"
}

object order1 {
    id = 1
    customerId = 1
    branchId = 101
    total = 15.98
}

object payment1 {
    id = 1
    orderId = 1
    amount = 15.98
    date = "2024-12-12"
}

object feedback1 {
    id = 1
    orderId = 1
    comments = "Great food!"
    rating = 5
}

object table1 {
    tableId = 1
    branchId = 101
}

object branch1 {
    branchId = 101
    city = "New York"
    province = "NY"
    name = "Downtown Branch"
}

object productStatus1 {
    orderId = 1
    productId = 1
    status = "Served"
}

customer1 -- order1 : Places
customer1 -- feedback1 : Provides
customer1 -- payment1 : Makes
order1 -- productStatus1 : Contains
order1 -- payment1 : Associated
order1 -- feedback1 : Generates
branch1 -- table1 : Contains
table1 -- order1 : Allocates
customer1 -- product1 : Views
customer1 -- product2 : Views
admin1 -- product1 : Manages
admin1 -- product2 : Manages
manager1 -- productStatus1 : Updates Status Of
manager1 -- branch1 : Manages

@enduml
