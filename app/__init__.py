from flask import Flask
from flask_dropzone import Dropzone

def create_app():
    app = Flask(__name__)
    
    app.config.update(
        UPLOAD_FOLDER_PATH='app/static/images/',
        DROPZONE_MAX_FILE_SIZE=4 * 1024 * 1024,
        DROPZONE_TIMEOUT=0.5 * 60 * 1000,
        SECRET_KEY="my_secret_key",
        DROPZONE_ALLOWED_FILE_TYPE='image',
        DROPZONE_REDIRECT_VIEW='routes.result',
    )

    dropzone = Dropzone(app)   # ← THIS MUST EXIST

    from app.routes import bp as routes_bp
    app.register_blueprint(routes_bp)

    return app
