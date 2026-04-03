class Factory:
    a = "Hello I am an attribute"
    def hello():
        print("Hello I am a method")

obj = Factory() # obj becomes an object who can access the class till now
obj2 = Factory()

print(obj.a)
obj.hello()