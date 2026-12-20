from typing import Generic, TypeVar, Type, Optional, List
from app.extensions import db

T = TypeVar("T")


class BaseRepository(Generic[T]):
    model: Type[T]

    def get_by_id(self, entity_id: int) -> Optional[T]:
        return db.session.get(self.model, entity_id)

    def get_all(self) -> List[T]:
        return db.session.query(self.model).all()

    def paginate(self, page: int = 1, per_page: int = 20):
        return db.paginate(
            db.select(self.model).order_by(self.model.id),
            page=page,
            per_page=per_page,
            error_out=False,
        )

    def add(self, entity: T) -> T:
        db.session.add(entity)
        db.session.commit()
        return entity

    def update(self, entity: T, **fields) -> T:
        for key, value in fields.items():
            setattr(entity, key, value)
        db.session.commit()
        return entity

    def delete(self, entity: T) -> None:
        db.session.delete(entity)
        db.session.commit()