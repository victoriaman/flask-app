import jwt
import uuid
from datetime import datetime, timedelta, timezone
from entities.refresh_token import RefreshToken

SECRET_KEY = "super-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

class JwtService:

    @staticmethod
    def create_access_token(user_id: int) -> str:
        payload = {
            "sub": str(user_id),
            "iat": datetime.now(tz=timezone.utc),
            "exp": datetime.now(tz=timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        }

        return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    
    @staticmethod
    def decode_token(token: str) -> dict:
        return jwt.decode(token, key=SECRET_KEY, algorithms=ALGORITHM)
    
    @staticmethod
    def create_refresh_token(user_id: int):
        jti = str(uuid.uuid4())
        payload = {
            "jti": jti,
            "sub": str(user_id),
            "type": "refresh",
            "iat": datetime.now(tz=timezone.utc),
            "exp": datetime.now(tz=timezone.utc) + timedelta(days=7),
        }

        token = jwt.encode(payload, key=SECRET_KEY, algorithm=ALGORITHM)

        return token, jti, payload.get("type"), int(payload.get("iat").timestamp()), int(payload.get("exp").timestamp())


