from repository.clientes_repository import ClientesRepository
from dao.clientes_dao import Cliente

class ClientesService:

    @staticmethod
    def listar_clientes():
        return ClientesRepository.get_all()

    @staticmethod
    def obtener_cliente(cliente_id):
        return ClientesRepository.get_by_id(cliente_id)

    @staticmethod
    def crear_cliente(data):
        nuevo_cliente = Cliente(nombre=data.get('nombre'))
        return ClientesRepository.add(nuevo_cliente)

    @staticmethod
    def actualizar_cliente(cliente_id, data):
        cliente = ClientesRepository.get_by_id(cliente_id)
        if not cliente:
            return None
        cliente.nombre = data.get('nombre', cliente.nombre)
        ClientesRepository.update()
        return cliente

    @staticmethod
    def eliminar_cliente(cliente_id):
        cliente = ClientesRepository.get_by_id(cliente_id)
        if not cliente:
            return False
        ClientesRepository.delete(cliente)
        return True
