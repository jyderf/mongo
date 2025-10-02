from flask import Blueprint, request, jsonify
from models import UserModel

user_bp = Blueprint("users", __name__)

@user_bp.route("/users", methods=["POST"])
def create_user():
    data = request.json
    user_id = UserModel.create_user(data)
    return jsonify({"message": "Usuario creado", "id": str(user_id)}), 201

@user_bp.route("/users", methods=["GET"])
def get_users():
    users = UserModel.get_all_users()
    for u in users:
        u["_id"] = str(u["_id"])
    return jsonify(users)

@user_bp.route("/users/<user_id>", methods=["GET"])
def get_user(user_id):
    user = UserModel.get_user(user_id)
    if user:
        user["_id"] = str(user["_id"])
        return jsonify(user)
    return jsonify({"error": "Usuario no encontrado"}), 404

@user_bp.route("/users/<user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.json
    result = UserModel.update_user(user_id, data)
    if result.modified_count > 0:
        return jsonify({"message": "Usuario actualizado"})
    return jsonify({"error": "No se actualizó ningún usuario"}), 404

@user_bp.route("/users/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    result = UserModel.delete_user(user_id)
    if result.deleted_count > 0:
        return jsonify({"message": "Usuario eliminado"})
    return jsonify({"error": "No se eliminó ningún usuario"}), 404
