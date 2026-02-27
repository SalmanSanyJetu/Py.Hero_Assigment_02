class ShoppingCart:
    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.items = []

    def add_item(self, name, price, quantity):
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def remove_item(self, name):
        self.items = [item for item in self.items if item['name'] != name]

    def total_price(self):
        return sum(item['price'] * item['quantity'] for item in self.items)

    def show_cart(self):
        print(f"--- {self.customer_name}'s Cart ---")
        for item in self.items:
            print(f"{item['name']} - ${item['price']} x {item['quantity']}")
        print(f"Total: ${self.total_price()}")


cart1 = ShoppingCart("Jitu")
cart1.add_item("Keyboard", 500, 1)
cart1.add_item("Mouse", 300, 1)
cart1.add_item("Monitor", 900, 2)
cart1.remove_item("Mouse")
cart1.show_cart()

cart2 = ShoppingCart("Binod")
cart2.add_item("Laptop", 1000, 1)
cart2.add_item("SSD", 800, 2)
cart2.add_item("RAM", 600, 4)
cart2.remove_item("RAM")
cart2.show_cart()