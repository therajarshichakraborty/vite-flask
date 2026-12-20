from flask import Blueprint, jsonify, request
from app.schemas import (
    user_create_schema,
    user_update_schema,
    user_response_schema,
    users_response_schema,
)
from app.services import UserService

users_bp = Blueprint("users", __name__, url_prefix="/users")
user_service = UserService()


@users_bp.get("")
def list_users():
    page = request.args.get("page", 1, type=int)
    per_page = min(request.args.get("per_page", 20, type=int), 100)
    pagination = user_service.list_users(page=page, per_page=per_page)
    return jsonify(
        {
            "items": users_response_schema.dump(pagination.items),
            "page": pagination.page,
            "per_page": pagination.per_page,
            "total": pagination.total,
            "pages": pagination.pages,
        }
    )


@users_bp.get("/<int:user_id>")
def get_user(user_id: int):
    return jsonify(user_response_schema.dump(user_service.get_user(user_id)))


@users_bp.post("")
def create_user():
    data = user_create_schema.load(request.get_json(silent=True) or {})
    user = user_service.create_user(data)
    return jsonify(user_response_schema.dump(user)), 201


@users_bp.patch("/<int:user_id>")
def update_user(user_id: int):
    data = user_update_schema.load(request.get_json(silent=True) or {})
    user = user_service.update_user(user_id, data)
    return jsonify(user_response_schema.dump(user))


@users_bp.delete("/<int:user_id>")
def delete_user(user_id: int):
    user_service.delete_user(user_id)
    return "", 204