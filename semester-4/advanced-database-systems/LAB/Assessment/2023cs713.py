class Hotel:
    def __init__(self, total_rooms):
        self.total_rooms = total_rooms
        self.available_rooms = total_rooms
        self.available_rooms_history = []

    def book_rooms(self, number_of_rooms_to_book):
        updated_available_rooms = self.available_rooms - number_of_rooms_to_book
        self.available_rooms_history.append(updated_available_rooms)
        return updated_available_rooms

    def block_rooms_for_maintenance(self, number_of_rooms_to_block):
        updated_total_rooms = self.total_rooms - number_of_rooms_to_block
        self.available_rooms_history.append(updated_total_rooms)
        return updated_total_rooms

    def commit(self, transaction):
        self.available_rooms = transaction
        self.available_rooms_history = [transaction]

    def get_available_rooms(self):
        return self.available_rooms

hotel_system = Hotel(total_rooms=10)
transaction1 = hotel_system.book_rooms(2)
print(f"Transaction 1: Available rooms after booking 2 rooms: {transaction1}")
transaction2 = hotel_system.block_rooms_for_maintenance(3)
print(f"Transaction 2: Available rooms after blocking 3 rooms for maintenance: {transaction2}")
hotel_system.commit(transaction1)
print(f"Committed Transaction 1: Available rooms: {hotel_system.get_available_rooms()}")
hotel_system.commit(transaction2)
print(f"Committed Transaction 2: Available rooms: {hotel_system.get_available_rooms()}")