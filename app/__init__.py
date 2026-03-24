from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

# crear instancia de la BD
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    # ⚠️ CONFIGURACIÓN (puedes cambiar luego a .env)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tareas.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    CORS(app)

    # importar rutas
    from .routes.tareas import tareas_bp
    app.register_blueprint(tareas_bp)

    return app