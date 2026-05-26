"""1"""
class Person():
    def __init__(self, age):
        self.__age = 17

    def set_age(self, new_age):
        if new_age < 0:
            raise ValueError('New age value is not appropriate.')
        self.__age = new_age

    def get_age(self):
        return self.__age


person1 = Person(1)
person1.set_age(30)
print(person1.get_age())
person1.set_age(-30)


"""2"""
class Animal():
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"My name is {self.name}. I am an animal.")


class Dog(Animal):
    def speak(self):
        print(f"My name is {self.name}. WOOOOF")


class Cat(Animal):
    def speak(self):
        print(f"My name is {self.name}. MEOOOOOW")

kitty = Cat('Lenya')
buddy = Dog('Bimo')
kitty.speak()
buddy.speak()

"""3"""
class Vehicle:
    def move(self):
        print("The vehicle is moving.")


class Rollers(Vehicle):
    def move(self):
        print("The rollers are spinning.")


class Bus(Vehicle):
    def move(self):
        print("The bus is driving.")


class Ecocar(Vehicle):
    def move(self):
        print("The ecocar is driving.")


toy_rollers = Rollers()
school_bus = Bus()
lixiang = Ecocar()

vehicles = [toy_rollers, school_bus, lixiang]
for v in vehicles:
    v.move()


"""4"""
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def area(self):
        return self.height * self.width

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

rect = Rectangle(10, 80)
circ = Circle(14)
print(rect.area())
print(circ.area())