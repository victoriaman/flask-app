from infrastructure.security.jwt_middleware import jwt_required
from functools import wraps

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        jwt_required()
        return fn(*args, **kwargs)
    
    return wrapper