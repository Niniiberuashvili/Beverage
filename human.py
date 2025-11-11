class Person:
    name : str
    personal_id : int
    height : float
    eye_color : str
    hair_color : str
    
    
    
    def __init__(self, name, personal_id, height, eye_color, hair_color):
        self.name = name
        self.personal_id = personal_id
        self.height = height
        self.eye_color = eye_color
        self.hair_color = hair_color
        
    def say_hello(self):
        print('gamarjoba me var {self.name}')
        
nini = Person(name=nini, personal_id="09979", height="1.73", eye_color="brown", hair_color="brown")
nini.say_hello()