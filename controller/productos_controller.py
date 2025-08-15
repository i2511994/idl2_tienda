from flask import Blueprint, request, jsonify
from service.productos_service import ProductosService

productos_bp = Blueprint('productos_bp', __name__)

@productos_bp.route('/', methods=['GET'])
def listar_productos():
    productos = ProductosService.listar_productos()
    return jsonify([p.to_dict() for p in productos]), 200

@productos_bp.route('/<int:producto_id>', methods=['GET'])
def obtener_producto(producto_id):
    producto = ProductosService.obtener_producto(producto_id)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify(producto.to_dict()), 200

@productos_bp.route('/', methods=['POST'])
def crear_producto():
    data = request.json
    if not data or 'nombre' not in data:
        return jsonify({"error": "Nombre es obligatorio"}), 400
    producto = ProductosService.crear_producto(data)
    return jsonify(producto.to_dict()), 201

@productos_bp.route('/<int:producto_id>', methods=['PUT'])
def actualizar_producto(producto_id):
    data = request.json
    producto = ProductosService.actualizar_producto(producto_id, data)
    if not producto:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify(producto.to_dict()), 200

@productos_bp.route('/<int:producto_id>', methods=['DELETE'])
def eliminar_producto(producto_id):
    resultado = ProductosService.eliminar_producto(producto_id)
    if not resultado:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify({"message": "Producto eliminado"}), 200
