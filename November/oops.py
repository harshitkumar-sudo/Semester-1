class car:
    # A simple blueprint (Class) for a car

    def __init__(self, brand, color):
        self.brand = brand          #Instance Variable
        self.color = color          #Instance Variable

    def start(self):
        print(f"The {self.color} {self.brand} is starting....Vrooom!")


#Creating (Instantiating) Objects of the car class
car1 = car("Toyota", "Red")
car2 = car("Honda", "Blue")
car3 = car("Ford", "Black")

car1.start()  # Calling the start method for car1
car3.start()  # Calling the start method for car3