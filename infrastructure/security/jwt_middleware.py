from flask import request, g
from werkzeug.exceptions import Unauthorized
from infrastructure.security.jwt_service import JwtService

def jwt_required():
    auth = request.headers.get("Authorization")

    if not auth or not auth.startswith("Bearer "):
        raise Unauthorized("Missing token or token is invalid")
    
    token = auth.split(" ")[1]

    try:
        payload = JwtService.decode_token(token)
        g.current_user_id = int(payload["sub"])
    except Exception as e:
        print(e)
        raise Unauthorized("Token is invalid or expired")