from dao.productos_dao import Producto
from db import db

class ProductosRepository:

    @staticmethod
    def get_all():
        return Producto.query.all()

    @staticmethod
    def get_by_id(producto_id):
        return Producto.query.get(producto_id)

    @staticmethod
    def add(producto):
        db.session.add(producto)
        db.session.commit()
        return producto

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def delete(producto):
        db.session.delete(producto)
        db.session.commit()
