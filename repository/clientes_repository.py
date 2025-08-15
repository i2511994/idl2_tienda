from dao.clientes_dao import Cliente
from db import db

class ClientesRepository:

    @staticmethod
    def get_all():
        return Cliente.query.all()

    @staticmethod
    def get_by_id(cliente_id):
        return Cliente.query.get(cliente_id)

    @staticmethod
    def add(cliente):
        db.session.add(cliente)
        db.session.commit()
        return cliente

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def delete(cliente):
        db.session.delete(cliente)
        db.session.commit()
