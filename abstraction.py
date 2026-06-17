import abc
class animal(abc.ABC):
    @abc.abstractmethod
    def eat(self):
            pass
    @abc.abstractmethod
    def sound(self):
            pass
class dog(animal):
    def eat(self):
        print(f'dog eats meat')
    def sound(self):
         print(f'dog sounds bow...bowww...!')
class horse(animal):
    def eat(self):
        print(f'horse eats grass')
    def sound(self):
         print(f'horse sounds chuk chuk')
d=dog()
d.eat()
h=horse()
h.sound()

              