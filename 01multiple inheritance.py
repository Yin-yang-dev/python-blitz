#parent classes
class Prey:
    def flee(self):
        print("This animal is running away")



class Predetor:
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