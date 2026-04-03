class Factory:
    def __init__(self,materials,zips,pockets):
        self.materials = materials
        self.zips = zips
        self.pockets = pockets

    def showdetails(self):
        print(self.materials,self.pockets,self.zips)

obj = Factory("Leather",3,3)
obj2 = Factory("Nylon",2,2)

print(obj.materials)