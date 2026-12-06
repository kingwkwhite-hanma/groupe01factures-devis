from flask import Flask
from app.config import Config
#from app.routes import register_routes

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    #db.init_app(app)        #initialisation des extensions
    #register_routes(app)    #Enregitrement des routes
    from app.routes.main import main
    app.register_blueprint(main)

    return app