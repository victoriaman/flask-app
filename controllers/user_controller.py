import math
from flask import Blueprint, request, jsonify, g
from entities.user import User
from infrastructure.repositories.user_repo_impl import SqlAlchemyUserRepo
from usecases.create_user import CreateUserUsecase
from usecases.get_users import GetUsers
from usecases.get_user import GetUser
from usecases.update_user import UpdateUser
from schemas.user_request import CreateUserRequest, UpdateUserRequest
from schemas.user_response import UserResponse
from schemas.user_list_response import UserListResponse
from schemas.page_meta_response import PageMeta
from exceptions.errors import PreconditionFailedError
from decorators.login_required import login_required
from core.core import Core
from core.simple_class import SimpleClass

user_bp = Blueprint("users_route", __name__, url_prefix="/api/v1/users")

# example of middleware
@user_bp.before_request
def auth_check():
    print('Run before each api')

@user_bp.route("", methods=["POST"])
def create_user():
    repo = SqlAlchemyUserRepo(g.db)
    create_user_uc = CreateUserUsecase(repo)

    req = CreateUserRequest(**request.json)
    try:
        user = create_user_uc.execute(req.name, req.age, req.password)
        return jsonify({
            "id": user.id,
            "name": user.name,
            "age": user.age
        }), 201
    
    except ValueError as e:
        return {
            "message": str(e)
        }, 404
    
@user_bp.route("", methods=["PUT"])
@login_required
def update_user():
    if_match = request.headers.get("If-Match")

    if not if_match:
        raise PreconditionFailedError("Missing If-Match header")
    
    repo = SqlAlchemyUserRepo(g.db)
    update_user_uc = UpdateUser(repo)

    req = UpdateUserRequest(**request.json)
    try:
        user = update_user_uc.execute(req.id, req.name, req.age, int(if_match))
        resp = jsonify({
            "id": user.id,
            "name": user.name,
            "age": user.age,
        })
        resp.headers["ETag"] = str(user.version)
        return resp, 201
    
    except ValueError as e:
        return {
            "message": str(e)
        }, 404

@user_bp.route("", methods = ["GET"])
@login_required
def get_users():
    repo = SqlAlchemyUserRepo(g.db)
    get_users_uc = GetUsers(repo)

    page = int(request.args.get("page"))
    size = int(request.args.get("size"))

    result = get_users_uc.execute(page, size)

    data: list[UserResponse] = [UserResponse.from_entity(u) for u in result["items"]]
    response: UserListResponse = UserListResponse(
        data=data,
        pagination=PageMeta(
            page=result["page"],
            size=result["size"],
            total_items=result["total"],
            total_pages= math.ceil(result["total"]/result["size"])
        )
    )
    return response.model_dump()

@user_bp.route("/name", methods = ["GET"])
@login_required
def find_users_by_name():
    repo = SqlAlchemyUserRepo(g.db)
    get_users_uc = GetUsers(repo)

    name = request.args.get("keyword")

    result = get_users_uc.find_by_name(name)

    data: list[UserResponse] = [UserResponse.from_entity(u) for u in result]
    return jsonify([serialize_user(u) for u in data])

@user_bp.route("/<int:id>", methods = ["GET"])
def get_user(id: int):
    repo = SqlAlchemyUserRepo(g.db)
    get_user_uc = GetUser(repo)

    # funcs = []
    # for i in range(3):
    #     funcs.append(lambda: i)
    # for f in funcs:
    #     print(f"f: {f}")

    Core.closure_v3()
    Core.primitive_immutable()
    Core.object_mutable()

    print(f"Function argument reference: {Core.function_argument_reference(1)}")
    print(f"Function argument reference: {Core.function_argument_reference(2)}")

    print(f"Function argument reference fixed: {Core.function_argument_reference_fixed(1)}")
    print(f"Function argument reference fixed: {Core.function_argument_reference_fixed(2)}")

    counter = Core.make_counter_closure()
    print(f"Make counter closure: {counter()}")
    print(f"Make counter closure: {counter()}")

    print("Closure V2 output")
    Core.closure_v2()
    print("Closure V2 fixed")
    Core.closure_v2_fixed()

    add5 = Core.make_adder_closure(5)
    print(f"make_adder: {add5(4)}")
    print(f"make_adder: {add5(5)}")

    sc = SimpleClass(1, "Hero")
    print(sc)

    user: User = get_user_uc.execute(id)
    resp = jsonify({
        "id": user.id,
        "name": user.name,
        "age": user.age
    })

    resp.headers["ETag"] = str(user.version)

    return resp, 200

def serialize_user(user: UserResponse):
    return {
        "id": user.id,
        "name": user.name,
        "age": user.age
    }