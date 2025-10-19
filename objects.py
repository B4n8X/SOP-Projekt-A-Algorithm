#Class containing all object elements
class Object():
    def __init__(self, posx, posy):
        if(posx >= 0 and posx <= 16 and posy >= 0 and posy <= 15):
            self.posx = posx
            self.posy = posy
            self.position = (posx, posy)
            self.g = 0
            self.h = 0
            self.f = self.g + self.h
            self.parent = None
        else:
            raise Exception("Object out of bounds")

#Subclass of Object
class Start(Object):
    def __init__(self, posx = 0, posy = 0):
        super().__init__(posx, posy)

#Subclass of Object
class End(Object):
    def __init__(self, posx = 0, posy = 0):
        super().__init__(posx, posy)

#Subclass of Object
class Wall(Object):
    def __init__(self, posx = 0, posy = 0):
        super().__init__(posx, posy)

#Subclass of Object
class Open(Object):
    def __init__(self, posx = 0, posy = 0):
        super().__init__(posx, posy)
