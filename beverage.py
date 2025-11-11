class Beverage:
    name: str
    size: str
    price: float
    
    def __init__(self, name, size, price):
        self.name = name
        self.size = size
        self.price = price
        
    def display(self):
        print(f"Beverage: {self.name}, Size: {self.size}, Price: {self.price}")    
        
class Coffee(Beverage):
    def __init__(self, name, size, price, milk):
        super().__init__(name, size, price)
        self.milk = milk
        
    def display(self):
        milk = "with milk" if self.milk else "no milk"
        print(f"Beverage: {self.name}, Size: {self.size}, Price: {self.price}, {milk}")