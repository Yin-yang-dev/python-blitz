class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

# parent classes:


class Prey(Animal):
    def flee(self):
        print("This animal is fleeing")


class Predator(Animal):
    def hunt(self):
        print("This animal is hunting")


# child classes:
class Rabbit(Prey):
    pass


class Hawk(Predator):
    def __inti__(self, wingspan, named):
        super().__init__("herh the hawk")
        self.wingspan = wingspan


class Fish(Prey, Predator):  # Multiple Inheritance!
    def __init__(self, species, name):
        #animal contructor is automatically called
        self.species = species 
        self.name = name


rabbit = Rabbit("Bugs Bunny")#Need to pass in name or animal class
hawk = Hawk()
fish = Fish("Goldfish, Goldie")

hawk.hunt()
rabbit.flee()
fish.hunt()
fish.flee()

# access methods from 2 levels back:
rabbit.eat()
hawk.sleep()
 