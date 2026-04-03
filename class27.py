class Students:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"{self.name} is your name and your marks are {self.marks}"

obj = Students("Aditya",95)

print(obj)


class Shooping:
    def __init(self,items):
        self.items = items

    def __len__(self):
        return len(Self.items)
    
obj = Shooping(['apple','milk','bread'])
obj2 = Shooping(['apple','banana'])

print(len(obj))