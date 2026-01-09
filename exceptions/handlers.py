from flask import Flask, jsonify, g
from pydantic import ValidationError
from exceptions.errors import ConflictError, NotFoundError, PreconditionFailedError
from sqlalchemy.orm.exc import StaleDataError
from werkzeug.exceptions import Unauthorized

def pydantic_error_to_dict(e: ValidationError) -> dict[str, str]:
    errors = {}
    for err in e.errors():
        field = err["loc"][0]
        errors[field] = err["msg"]
    return errors

def register_error_handlers(app: Flask):

    @app.errorhandler(ValidationError)
    def handle_validation_error(e: ValidationError):
        return jsonify({
            "message": "Validation error",
            "errors": pydantic_error_to_dict(e)
        }), 400
    
    @app.errorhandler(NotFoundError)
    def handle_not_found_error(e: NotFoundError):
        return jsonify({
            "message": "Not found error",
            "errors": str(e)
        }), 404
    
    @app.errorhandler(Exception)
    def handle_internal_error(e: Exception):
        print(e)
        return jsonify({
            "message": "Internal server error"
        }), 500
    
    @app.errorhandler(StaleDataError)
    def handle_stale_data(e: StaleDataError):
        # phải tự rollback vì mình đã define error handler này rồi, 
        # nên khi session_middleware -> teardown_request, exception sẽ là None và db.commit sẽ được gọi, 
        # nhưng lúc này transaction chưa được rollback nên sẽ throw lỗi khác
        db = g.db
        db.rollback()
        return jsonify({
            "message": "Conflict",
            "errors": "Resource was modified by another request"
        }), 409
    
    @app.errorhandler(ConflictError)
    def handle_stale_data(e: ConflictError):
        return jsonify({
            "message": "Conflict",
            "errors": "Resource was modified by another request (manually handle)"
        }), 409
    
    @app.errorhandler(PreconditionFailedError)
    def handle_precondition_failed(e: PreconditionFailedError):
        return jsonify({
            "message": "Precondition failed",
            "errors": str(e)
        }), 412, 

    @app.errorhandler(Unauthorized)
    def handle_unauthorized(e: Unauthorized):
        return jsonify({
            "message": "Unauthorized",
            "errors": str(e)
        }), 401