from db import db

class DetallePedido(db.Model):
    __tablename__ = 'detalle_pedidos'

    id = db.Column(db.Integer, primary_key=True)
    pedido_id = db.Column(db.Integer, db.ForeignKey('pedidos.id'), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'pedido_id': self.pedido_id
        }
