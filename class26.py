from abc import ABC, abstractmethod

class Anmal(ABC):
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):
    def sound(self):
        pass
    def hello(self):
        print("I am a dog and I woof")

obj = Dog()