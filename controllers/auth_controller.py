from flask import Blueprint, request, jsonify, g
from infrastructure.security.jwt_service import JwtService
from usecases.login_user import LoginUser
from usecases.refresh_token import CreateRefreshToken
from usecases.logout import Logout
from infrastructure.repositories.user_repo_impl import SqlAlchemyUserRepo
from infrastructure.repositories.refresh_token_repo_impl import SqlAlchemyRefreshTokenRepo
from schemas.login_request import LoginRequest
from werkzeug.exceptions import Unauthorized
from decorators.login_required import login_required

auth_bp = Blueprint("auth", __name__, url_prefix="/api/v1/auth")

@auth_bp.post("/login")
def login():
    repo = SqlAlchemyUserRepo(g.db)
    refresh_token_repo = SqlAlchemyRefreshTokenRepo(g.db)
    login_user_uc = LoginUser(repo)
    create_refresh_token_uc = CreateRefreshToken(refresh_token_repo)

    req = LoginRequest(**request.json)

    user = login_user_uc.execute(req.username, req.password)

    token: str = JwtService.create_access_token(user.id)
    new_refresh_token = create_refresh_token_uc.execute(user.id, None)

    return {
        "access_token": token,
        "refresh_token": new_refresh_token,
        "token_type": "Bearer"
    }, 200

@auth_bp.post("/refresh-token")
def refresh_token():
    repo = SqlAlchemyRefreshTokenRepo(g.db)
    create_refresh_token_uc = CreateRefreshToken(repo)
    refresh_token = request.get_json().get("refresh_token")

    if not refresh_token:
        raise Unauthorized("Missing refresh_token in body")

    refresh_token_info = JwtService.decode_token(refresh_token)
    user_id = int(refresh_token_info.get("sub"))
    jti_refresh_token = refresh_token_info.get("jti")

    new_access_token: str = JwtService.create_access_token(user_id)
    new_refresh_token = create_refresh_token_uc.execute(user_id, jti_refresh_token)

    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token
    }, 200

@auth_bp.post("/logout")
@login_required
def logout():
    repo = SqlAlchemyRefreshTokenRepo(g.db)
    logout_uc = Logout(repo)
    logout_uc.execute(g.current_user_id)

    return {
        "message": "Success"
    }, 200