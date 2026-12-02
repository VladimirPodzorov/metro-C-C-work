from flask import Flask
from views.upload_file import upload_file
from views.manual_ord_load import manual_upload
from views.move_arts import move_arts
from database.models import init_db
from views.upload_items import items_upload
from views.quota import quota


def create_app():
    app = Flask(__name__)
    app.config["UPLOAD_FOLDER"] = "uploads"
    app.config["WTF_CSRF_ENABLED"] = False
    app.register_blueprint(upload_file, url_prefix="/")
    app.register_blueprint(manual_upload)
    app.register_blueprint(move_arts)
    app.register_blueprint(items_upload)
    app.register_blueprint(quota)
    return app


def main():
    init_db()
    app = create_app()
    app.run(debug=True)


if __name__ == "__main__":
    main()
