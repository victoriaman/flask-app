from flask import Flask
from flask_cors import CORS
from controllers.user_controller import user_bp
from controllers.auth_controller import auth_bp
from infrastructure.session_middleware import init_session_middleware

from exceptions.handlers import register_error_handlers

app = Flask(__name__)

CORS(
    app,
    supports_credentials=True,
    resources={
        r"/api/*": {
            "origins": "http://localhost:3000"
        }
    }
)
app.register_blueprint(user_bp)
app.register_blueprint(auth_bp)

# init db session per request
init_session_middleware(app)

# global error handler
register_error_handlers(app)

if __name__ == "__main__":
    app.run(debug=True)