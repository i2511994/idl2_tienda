from flask import Blueprint, request, jsonify
from service.clientes_service import ClientesService

clientes_bp = Blueprint('clientes_bp', __name__)

@clientes_bp.route('/', methods=['GET'])
def listar_clientes():
    clientes = ClientesService.listar_clientes()
    return jsonify([c.to_dict() for c in clientes]), 200

@clientes_bp.route('/<int:cliente_id>', methods=['GET'])
def obtener_cliente(cliente_id):
    cliente = ClientesService.obtener_cliente(cliente_id)
    if not cliente:
        return jsonify({"error": "Cliente no encontrado"}), 404
    return jsonify(cliente.to_dict()), 200

@clientes_bp.route('/', methods=['POST'])
def crear_cliente():
    data = request.json
    if not data or 'nombre' not in data:
        return jsonify({"error": "Nombre es obligatorio"}), 400
    cliente = ClientesService.crear_cliente(data)
    return jsonify(cliente.to_dict()), 201

@clientes_bp.route('/<int:cliente_id>', methods=['PUT'])
def actualizar_cliente(cliente_id):
    data = request.json
    cliente = ClientesService.actualizar_cliente(cliente_id, data)
    if not cliente:
        return jsonify({"error": "Cliente no encontrado"}), 404
    return jsonify(cliente.to_dict()), 200

@clientes_bp.route('/<int:cliente_id>', methods=['DELETE'])
def eliminar_cliente(cliente_id):
    resultado = ClientesService.eliminar_cliente(cliente_id)
    if not resultado:
        return jsonify({"error": "Cliente no encontrado"}), 404
    return jsonify({"message": "Cliente eliminado"}), 200
