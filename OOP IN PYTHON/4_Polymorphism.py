#Lesson: 4 Polymorphism , super() method

class Payment:
    def pay(self, amount):
        print("Processing payment...")   # base behavior


class UPI(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")


class Card(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Card")


class Cash(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Cash")


# Create objects
payments = [UPI(), Card(), Cash()]

# Use polymorphism
for p in payments:
    p.pay(100)