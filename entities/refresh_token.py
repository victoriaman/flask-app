class RefreshToken:
    def __init__(self, jti: str, sub: str, type: str, iat: int, exp: int):
        self.jti = jti
        self.sub = sub
        self.type = type
        self.iat = iat
        self.exp = exp
    
    def __str__(self):
        return f"{self.jti} : {self.sub} : {self.exp}"