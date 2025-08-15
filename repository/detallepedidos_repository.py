from dao.detallepedidos_dao import DetallePedido
from db import db

class DetallePedidosRepository:

    @staticmethod
    def get_all():
        return DetallePedido.query.all()

    @staticmethod
    def get_by_id(detalle_id):
        return DetallePedido.query.get(detalle_id)

    @staticmethod
    def add(detalle):
        db.session.add(detalle)
        db.session.commit()
        return detalle

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def delete(detalle):
        db.session.delete(detalle)
        db.session.commit()
