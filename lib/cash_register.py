class CashRegister:
    def __init__(self, discount=0):
        # Initialize attributes as required by the tests
        self.discount = discount
        self.total = 0
        self.items = []

    def add_item(self, title, price, quantity=1):
        # Update the total based on price and quantity
        self.total += price * quantity
        
        # Add the title to the items list once for each unit of quantity
        for _ in range(quantity):
            self.items.append(title)
        
        # Keep track of the last amount added specifically for voiding
        self._last_transaction_amount = price * quantity
        self._last_transaction_count = quantity

    def apply_discount(self):
        if self.discount > 0:
            # Calculate discount (e.g., 20 means 20% off)
            reduction = self.total * (self.discount / 100)
            self.total -= reduction
            print(f"After the discount, the total comes to ${int(self.total)}.")
        else:
            print("There is no discount to apply.")

    def void_last_transaction(self):
        if self.items:
            # Subtract the last total added from the running total
            self.total -= self._last_transaction_amount
            
            # Remove the last N items added from the items list
            for _ in range(self._last_transaction_count):
                if self.items:
                    self.items.pop()
            
            # Reset trackers to avoid double-voiding the same transaction logic
            self._last_transaction_amount = 0
            self._last_transaction_count = 0