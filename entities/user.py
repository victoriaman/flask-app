class User:
    def __init__(self, id: int, name: str, age: int, version: int, password: str=""):
        if not name:
            raise ValueError("Name is required")
        
        if age < 0:
            raise ValueError("Age must be positive")
        self.id = id
        self.name = name
        self.age = age
        self.password = password
        self.version = version
    
    def __str__(self):
        return f"{self.id} : {self.name} : {self.age}"