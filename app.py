from flask import Flask
from config import Config
from db import db
from controller.clientes_controller import clientes_bp
from controller.productos_controller import productos_bp
from controller.pedidos_controller import pedidos_bp
from controller.detallepedidos_controller import detallepedidos_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    app.register_blueprint(clientes_bp, url_prefix='/clientes')
    app.register_blueprint(productos_bp, url_prefix='/productos')
    app.register_blueprint(pedidos_bp, url_prefix='/pedidos')
    app.register_blueprint(detallepedidos_bp, url_prefix='/detallepedidos')

    @app.route('/')
    def home():
        return {"message": "API Tienda Básica funcionando"}

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=8080)
