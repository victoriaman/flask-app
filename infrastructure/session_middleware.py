from flask import g, Flask
from infrastructure.db import Session

def init_session_middleware(app: Flask):

    @app.before_request
    def create_session():
        g.db = Session()

    @app.teardown_request
    def shutdown_session(exception=None):
        db = g.pop("db", None)

        if db is None:
            return
        
        try:
            if exception is None:
                db.commit()
            else:
                db.rollback()
        finally:
            db.close()
            Session.remove()