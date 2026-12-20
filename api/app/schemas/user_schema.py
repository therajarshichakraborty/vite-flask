from marshmallow import fields, validate
from app.extensions import ma


class UserCreateSchema(ma.Schema):
    name = fields.String(required=True, validate=validate.Length(min=1, max=120))
    email = fields.Email(required=True)


class UserUpdateSchema(ma.Schema):
    name = fields.String(validate=validate.Length(min=1, max=120))
    email = fields.Email()
    is_active = fields.Boolean()


class UserResponseSchema(ma.Schema):
    id = fields.Integer()
    name = fields.String()
    email = fields.String()
    is_active = fields.Boolean()
    created_at = fields.DateTime()
    updated_at = fields.DateTime()


user_create_schema = UserCreateSchema()
user_update_schema = UserUpdateSchema()
user_response_schema = UserResponseSchema()
users_response_schema = UserResponseSchema(many=True)