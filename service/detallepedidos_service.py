from repository.detallepedidos_repository import DetallePedidosRepository
from dao.detallepedidos_dao import DetallePedido

class DetallePedidosService:

    @staticmethod
    def listar_detalles():
        return DetallePedidosRepository.get_all()

    @staticmethod
    def obtener_detalle(detalle_id):
        return DetallePedidosRepository.get_by_id(detalle_id)

    @staticmethod
    def crear_detalle(data):
        nuevo_detalle = DetallePedido(pedido_id=data.get('pedido_id'))
        return DetallePedidosRepository.add(nuevo_detalle)

    @staticmethod
    def actualizar_detalle(detalle_id, data):
        detalle = DetallePedidosRepository.get_by_id(detalle_id)
        if not detalle:
            return None
        detalle.pedido_id = data.get('pedido_id', detalle.pedido_id)
        DetallePedidosRepository.update()
        return detalle

    @staticmethod
    def eliminar_detalle(detalle_id):
        detalle = DetallePedidosRepository.get_by_id(detalle_id)
        if not detalle:
            return False
        DetallePedidosRepository.delete(detalle)
        return True
