from repository.productos_repository import ProductosRepository
from dao.productos_dao import Producto

class ProductosService:

    @staticmethod
    def listar_productos():
        return ProductosRepository.get_all()

    @staticmethod
    def obtener_producto(producto_id):
        return ProductosRepository.get_by_id(producto_id)

    @staticmethod
    def crear_producto(data):
        nuevo_producto = Producto(nombre=data.get('nombre'))
        return ProductosRepository.add(nuevo_producto)

    @staticmethod
    def actualizar_producto(producto_id, data):
        producto = ProductosRepository.get_by_id(producto_id)
        if not producto:
            return None
        producto.nombre = data.get('nombre', producto.nombre)
        ProductosRepository.update()
        return producto

    @staticmethod
    def eliminar_producto(producto_id):
        producto = ProductosRepository.get_by_id(producto_id)
        if not producto:
            return False
        ProductosRepository.delete(producto)
        return True
