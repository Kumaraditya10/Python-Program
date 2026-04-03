class Animal:
    gender = "Male" # class attribute

    name = "Lion"
    def __init__(self,name,age):
        self.name = name #instance attribute
        self.age = age #instance attribute

    def speak():
        print("lion is roring")

    def info(): # instance method
        print("this is method")

    @classmethod
    def classmethod(cls): # class method
        print(f"{cls.gender} is your gender")

obj = Animal()