from flask import Flask
from flask_pymongo import PyMongo
from controllers import user_bp
from models import UserModel

app = Flask(__name__)

# Configuración de la base de datos
app.config["MONGO_URI"] = "mongodb://localhost:27017/mi_db"
mongo = PyMongo(app)

# Inicializar el modelo con la colección 'usuarios'
UserModel.init(mongo)

# Registrar el blueprint
app.register_blueprint(user_bp)

@app.route("/")
def index():
    return "API Flask + MongoDB funcionando en la colección 'usuarios'"
