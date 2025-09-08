# Base class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start(self):
        print(f"{self.brand} {self.model} is starting...")

    def stop(self):
        print(f"{self.brand} {self.model} is stopping...")

# Subclass for Cars
class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)
        self.doors = doors

    def open_trunk(self):
        print(f"{self.brand} {self.model} trunk is open.")

# Subclass for Bikes
class Bike(Vehicle):
    def __init__(self, brand, model, bike_type):
        super().__init__(brand, model)
        self.bike_type = bike_type

    def rev_engine(self):
        print(f"{self.brand} {self.model} ({self.bike_type}) engine revving...")

bmw_m5 = Car("BMW", "M5", 4)
mercedes_w205 = Car("Mercedes", "W205", 4)
ford_ranger = Car("Ford", "Ranger", 4)

honda_bike = Bike("Honda", "CBR500R", "Sport")
bmw_bike = Bike("BMW", "R1250GS", "Adventure")
kawasaki_bike = Bike("Kawasaki", "Ninja ZX-10R", "Sport")

print("== Cars ==")
for car in [bmw_m5, mercedes_w205, ford_ranger]:
    car.start()
    car.open_trunk()
    car.stop()
    print()

print("== Bikes ==")
for bike in [honda_bike, bmw_bike, kawasaki_bike]:
    bike.start()
    bike.rev_engine()
    bike.stop()
    print()

    #QUESTION 2
    import math


    # Base class
    class Shape:
        def area(self):
            raise NotImplementedError("Subclasses must implement area method")


    # Circle subclass
    class Circle(Shape):
        def __init__(self, radius):
            self.radius = radius

        def area(self):
            return math.pi * self.radius ** 2


    # Rectangle subclass
    class Rectangle(Shape):
        def __init__(self, width, height):
            self.width = width
            self.height = height

        def area(self):
            return self.width * self.height


    # Triangle subclass
    class Triangle(Shape):
        def __init__(self, base, height):
            self.base = base
            self.height = height

        def area(self):
            return 0.5 * self.base * self.height


    # Function to calculate total area
    def total_area(shapes):
        total = 0
        for shape in shapes:
            total += shape.area()  # Polymorphism in action
        return total


    #QUESTION 3
    class Shape:
        def _init_(self):
            print("Shape initialized.")

        def calculate_area(self):
            # This could be an abstract method in a real example.
            print("Shape's calculate_area() called (does nothing).")


    class Rectangle(Shape):
        def _init_(self, width, height):
            # Call Shape's constructor during initialization
            super()._init_()
            self.width = width
            self.height = height

        def calculate_area(self):
            # Call the Shape's _init_ from here (unusual, but for demonstration)
            print("Rectangle's calculate_area() started.")


            super()._init_()

            area = self.width * self.height
            print(f"Rectangle area: {area}")
            return area


  #QUESTION 4
    class Dog:
        def make_sound(self):
            return "Woof!"


    class Cat:
        def make_sound(self):
            return "Meow!"


    def process_sound(sound_object):
        sound = sound_object.make_sound()
        print(f"The animal says: {sound}")


    # Create instances
    dog = Dog()
    cat = Cat()

 #QUESTION 5
from abc import ABC, abstractmethod


# Abstract Base Class
class FileHandler(ABC):

    @abstractmethod
    def read(self, file_path):
        pass

    @abstractmethod
    def write(self, file_path, data):
        pass


# Concrete class for handling text files
class TextFileHandler(FileHandler):

    def read(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            data = f.read()
        print(f"Reading from text file: {file_path}")
        return data

    def write(self, file_path, data):
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(data)
        print(f"Writing to text file: {file_path}")


# Concrete class for handling binary files
class BinaryFileHandler(FileHandler):

    def read(self, file_path):
        with open(file_path, 'rb') as f:
            data = f.read()
        print(f"Reading from binary file: {file_path}")
        return data

    def write(self, file_path, data):
        with open(file_path, 'wb') as f:
            f.write(data)
        print(f"Writing to binary file:

