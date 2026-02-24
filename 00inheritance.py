class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
            print(f"{self.name} is eating")

    def sleep(self):
            print(f"{self.name} is sleeping")

animal = Animal("greg")
animal.eat()
animal.sleep()



#inheritance - what grammy left us

class Dog(Animal): #notice the () with the parent class
      def speak(self):
            print(f"{self.name} says Woof")
class Cat(Animal): #notice the () with the parent class
        def speak(self):
            print(f"{self.name} says meow")
class Rabbit(Animal): #notice the () with the parent class
        def speak(self):
            print(f"{self.name} goes Boing")
class Fish(Animal):
      def swim(self):
            print(f"{self.name} is swimming")
dog = Dog("Otto")
cat = Cat("pasta")
rabbit = Rabbit("greg")
dog.sleep()
cat.eat()
rabbit.sleep()

dog.speak()
cat.speak()
rabbit.speak()

#why use this:
# Inheritance allows a class to reuse code from another class.
# The parent class provides common attributes and methods.
# Child classes inherit them and can also have unique behaviors.
# This helps make your code shorter, easier to maintain, and more flexible.