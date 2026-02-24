class Animal:

    def eat(self):
            print(f"this animal is eating")

    def sleep(self):
            print(f"this animal is sleeping")


#








#parent classes
class Prey(Animal):
    def flee(self):
        print("This animal is running away")



class Predetor(Animal):
    def hunt(self):
        print("This animal is hunting")


# child class

class Rabbit(Prey):
    pass

class Hawk(Predetor):
    pass

class Fish(Prey, Predetor):
    pass

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

hawk.hunt()
rabbit.flee()
fish.hunt()
fish.flee()

rabbit.eat()
rabbit.eat()