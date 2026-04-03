class Animal:       # parent class, super class
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def info(self):
        print(f"your name is {self.name} and your age is {self.age}")


class Human(Animal): #child class, sub class
    def __init__(self, name, age):
        super().__init__(name, age)


obj = Animal("lion",12)
obj2 = Human("Aditya",20)