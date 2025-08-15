from flask import Blueprint, request, jsonify
from service.detallepedidos_service import DetallePedidosService

detallepedidos_bp = Blueprint('detallepedidos_bp', __name__)

@detallepedidos_bp.route('/', methods=['GET'])
def listar_detalles():
    detalles = DetallePedidosService.listar_detalles()
    return jsonify([d.to_dict() for d in detalles]), 200

@detallepedidos_bp.route('/<int:detalle_id>', methods=['GET'])
def obtener_detalle(detalle_id):
    detalle = DetallePedidosService.obtener_detalle(detalle_id)
    if not detalle:
        return jsonify({"error": "Detalle no encontrado"}), 404
    return jsonify(detalle.to_dict()), 200

@detallepedidos_bp.route('/', methods=['POST'])
def crear_detalle():
    data = request.json
    if not data or 'pedido_id' not in data:
        return jsonify({"error": "pedido_id es obligatorio"}), 400
    detalle = DetallePedidosService.crear_detalle(data)
    return jsonify(detalle.to_dict()), 201

@detallepedidos_bp.route('/<int:detalle_id>', methods=['PUT'])
def actualizar_detalle(detalle_id):
    data = request.json
    detalle = DetallePedidosService.actualizar_detalle(detalle_id, data)
    if not detalle:
        return jsonify({"error": "Detalle no encontrado"}), 404
    return jsonify(detalle.to_dict()), 200

@detallepedidos_bp.route('/<int:detalle_id>', methods=['DELETE'])
def eliminar_detalle(detalle_id):
    resultado = DetallePedidosService.eliminar_detalle(detalle_id)
    if not resultado:
        return jsonify({"error": "Detalle no encontrado"}), 404
    return jsonify({"message": "Detalle eliminado"}), 200
