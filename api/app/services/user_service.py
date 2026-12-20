from app.errors import ConflictError, NotFoundError
from app.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:
    def __init__(self, repository: UserRepository | None = None):
        self.repository = repository or UserRepository()

    def list_users(self, page: int = 1, per_page: int = 20):
        return self.repository.paginate(page=page, per_page=per_page)

    def get_user(self, user_id: int) -> User:
        user = self.repository.get_by_id(user_id)
        if not user:
            raise NotFoundError(f"User {user_id} not found")
        return user

    def create_user(self, data: dict) -> User:
        if self.repository.get_by_email(data["email"]):
            raise ConflictError("A user with this email already exists")
        return self.repository.add(User(**data))

    def update_user(self, user_id: int, data: dict) -> User:
        user = self.get_user(user_id)
        new_email = data.get("email")
        if new_email and new_email != user.email:
            if self.repository.get_by_email(new_email):
                raise ConflictError("A user with this email already exists")
        return self.repository.update(user, **data)

    def delete_user(self, user_id: int) -> None:
        user = self.get_user(user_id)
        self.repository.delete(user)