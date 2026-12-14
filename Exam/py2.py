class Animal:
    def __init__(self, name):
        self.name = name
 
    def sound(self):
        return "..."
 
class Dog(Animal):
    def sound(self):
        return "Woof!"
 
class Cat(Animal):
    def sound(self):
        return "Meow!"
 
class Bird(Animal):
    def sound(self):
        return "Tweet!"
 
animals = [Dog("Rex"), Cat("Milo"), Bird("Tweety")]
 
for a in animals:
    print(f"{a.name} says {a.sound()}")    # polymorphism in action
