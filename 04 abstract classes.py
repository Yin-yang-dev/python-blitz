#An abstract Class is a class that CANT be instatiated on its own
#You CANT creat on object directly
from abc import ABC, abstractmethod
#ABC lets us define an abstract base class
#@abstractmenthod - will be a decorator we use to mark specific methods that must be implemented.

#create an abstract base class byinheriting from ABC
class Vehicle(ABC):
    @abstractmethod
    def go(self):
        pass
    @abstractmethod
    def stop(self):
        pass

#we gotta make a child class for this next step
class Car(Vehicle):
    def go(self):
        print("The car is going")

    def stop(self):
        print("The car stopped")


class Boat(Vehicle):
    def go(self):
        print("The boat is going")

    def stop(self):
        print("The bota stopped")
    def sink(self):
        print("wow its the titanic")


car = Car()
car.go()
car.stop()

boat = Boat()
boat.go()
boat.stop()