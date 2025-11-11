class Animal:
    name: str
    height: float
    eye_color: str
    weight: float
    
    def __init__(self, name, height, eye_color, weight):
        self.name = name
        self.height = height
        self.eye_color = eye_color
        self.weight = weight
        
    def sound(self, name):
        print(" i am an animal")
    
class Dog(Animal):
    def __init__(self, name, height, eye_color, weight):
        super().__init__(name, height, eye_color, weight)
        
    def sound(self):
        print("woof")
        
class Cat(Animal):
    def __init__(self, name, height, eye_color, weight):
        super().__init__(name, height, eye_color, weight)
        
    def sound(self):
        print("meow")
        
class MunjiKata(Animal):
    def __init__(self, name, height, eye_color, weight):
        super().__init__(name, height, eye_color, weight)
    def sound(self):
        
jeka_dzagli = Dog("jeka", 25, "shavi", 20.2)
fiso_kata = Cat("fiso", 15, "shavi", 10.3)    
munji = MunjiKata("munji", 15, "shavi", 1.2)
jeka_dzagli.sound()
fiso_kata.sound()
munji.sound()
