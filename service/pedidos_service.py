from repository.pedidos_repository import PedidosRepository
from dao.pedidos_dao import Pedido

class PedidosService:

    @staticmethod
    def listar_pedidos():
        return PedidosRepository.get_all()

    @staticmethod
    def obtener_pedido(pedido_id):
        return PedidosRepository.get_by_id(pedido_id)

    @staticmethod
    def crear_pedido(data):
        nuevo_pedido = Pedido(cliente_id=data.get('cliente_id'))
        return PedidosRepository.add(nuevo_pedido)

    @staticmethod
    def actualizar_pedido(pedido_id, data):
        pedido = PedidosRepository.get_by_id(pedido_id)
        if not pedido:
            return None
        pedido.cliente_id = data.get('cliente_id', pedido.cliente_id)
        PedidosRepository.update()
        return pedido

    @staticmethod
    def eliminar_pedido(pedido_id):
        pedido = PedidosRepository.get_by_id(pedido_id)
        if not pedido:
            return False
        PedidosRepository.delete(pedido)
        return True
