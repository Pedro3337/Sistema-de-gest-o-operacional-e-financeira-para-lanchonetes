from turtle import mode
from uuid import UUID

from modules.users.infracstruture.models import User
from modules.users.domain.entities import UserEntity
from modules.users.domain.repositories import IUserRepository


class UserRepository(IUserRepository):
    def save(self, entity: UserEntity) -> UserEntity:
        User.objects.update_or_create(
            id=entity.id,
            defaults={
                'name': entity.name,
                'email': entity.email,
                'password': entity.password,
                'role': entity.role,
                'is_actived': entity.is_actived,
                'date_created': entity.date_created
            }
        )

        return entity

    def find_by_email(self, email: str) -> UserEntity:
        try:
            return self._to_models(User.objects.get(email=email))
        except User.DoesNotExist:
            return None

    def very_exists_by_email(self, email: str) -> bool:
        try:
            return User.objects.filter(email=email).exists()
        except User.DoesNotExist:
            return False

    def find_by_id(self, id: UUID) ->UserEntity:
        try:
            return self._to_models(User.objects.get(id=id))
        except User.DoesNotExist:
            return None

    def _to_models(self, model: User) -> UserEntity:
        return UserEntity(
            id=model.id,
            name=model.name,
            email=model.email,
            password=model.password,
            role=model.role,
            is_actived=model.is_actived,
            date_created=model.date_created
        )