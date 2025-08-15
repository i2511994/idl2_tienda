from flask import Blueprint, request, jsonify
from service.pedidos_service import PedidosService

pedidos_bp = Blueprint('pedidos_bp', __name__)

@pedidos_bp.route('/', methods=['GET'])
def listar_pedidos():
    pedidos = PedidosService.listar_pedidos()
    return jsonify([p.to_dict() for p in pedidos]), 200

@pedidos_bp.route('/<int:pedido_id>', methods=['GET'])
def obtener_pedido(pedido_id):
    pedido = PedidosService.obtener_pedido(pedido_id)
    if not pedido:
        return jsonify({"error": "Pedido no encontrado"}), 404
    return jsonify(pedido.to_dict()), 200

@pedidos_bp.route('/', methods=['POST'])
def crear_pedido():
    data = request.json
    if not data or 'cliente_id' not in data:
        return jsonify({"error": "cliente_id es obligatorio"}), 400
    pedido = PedidosService.crear_pedido(data)
    return jsonify(pedido.to_dict()), 201

@pedidos_bp.route('/<int:pedido_id>', methods=['PUT'])
def actualizar_pedido(pedido_id):
    data = request.json
    pedido = PedidosService.actualizar_pedido(pedido_id, data)
    if not pedido:
        return jsonify({"error": "Pedido no encontrado"}), 404
    return jsonify(pedido.to_dict()), 200

@pedidos_bp.route('/<int:pedido_id>', methods=['DELETE'])
def eliminar_pedido(pedido_id):
    resultado = PedidosService.eliminar_pedido(pedido_id)
    if not resultado:
        return jsonify({"error": "Pedido no encontrado"}), 404
    return jsonify({"message": "Pedido eliminado"}), 200
