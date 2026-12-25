from abc import ABC,abstractmethod
from uuid import UUID

from modules.users.infracstruture.models import User
from modules.users.domain.entities import UserEntity

class IUserRepository(ABC):
    @abstractmethod
    def save(self, entity: UserEntity) -> UserEntity:
        ...

    @abstractmethod
    def find_by_email(self, email: str) -> UserEntity:
        ...

    @abstractmethod
    def very_exists_by_email(self, email: str) -> bool:
        ...

    @abstractmethod
    def find_by_id(self, id: UUID) ->UserEntity:
        ...

    @abstractmethod
    def _to_models(self, model: User) -> UserEntity:
        ...
