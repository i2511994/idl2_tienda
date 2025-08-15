from dao.pedidos_dao import Pedido
from db import db

class PedidosRepository:

    @staticmethod
    def get_all():
        return Pedido.query.all()

    @staticmethod
    def get_by_id(pedido_id):
        return Pedido.query.get(pedido_id)

    @staticmethod
    def add(pedido):
        db.session.add(pedido)
        db.session.commit()
        return pedido

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def delete(pedido):
        db.session.delete(pedido)
        db.session.commit()
