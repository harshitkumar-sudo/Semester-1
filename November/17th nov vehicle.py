class Vehicle:
    def __init__(self, vehicle_number, brand, price):
        self.vehicle_number = vehicle_number
        self.brand = brand
        self.price = price

    def apply_discount(self, discount_percentage):
        if 0 < discount_percentage < 100:
            discount_amount = (discount_percentage / 100) * self.price
            self.price -= discount_amount
            print(f"Discount of {discount_percentage}% applied. New price is {self.price}.")
        else:
            raise ValueError("Invalid discount percentage. It must be between 0 and 100.")

    def display(self):
        print(f"Vehicle Number: {self.vehicle_number}, Brand: {self.brand}, Price: {self.price}")

class ElectricVehicle(Vehicle):
    def __init__(self, vehicle_number, brand, price, battery_capacity):
        super().__init__(vehicle_number, brand, price)
        self.battery_capacity = battery_capacity

    def display_info(self):
        print(f"Vehicle Number: {self.vehicle_number}, Brand: {self.brand}, Price: {self.price}, Battery Capacity: {self.battery_capacity} kWh")

car=ElectricVehicle("EV123", "Tesla", 50000, 75)
car.display_info()
car.apply_discount(10)