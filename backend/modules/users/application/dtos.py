from datetime import datetime
from uuid import UUID

from pydantic import  BaseModel

from modules.users.domain.entities import UserEntity
from modules.users.domain.role import UserRole

class UserInDTO(BaseModel):
    email: str
    password: str

class UserOutDTO(BaseModel):
    id: UUID
    name: str
    email: str
    role: UserRole
    is_actived: bool
    date_created: datetime

    @classmethod
    def from_domain(cls, entity: UserEntity):
        return cls(
            id = str(entity.id),
            name = entity.name,
            email = entity.email,
            role = entity.role,
            is_actived = entity.is_actived,
            date_created = entity.date_created
        )

class UserResponseDTO(BaseModel):
    user: UserOutDTO
    acess_token: str

class UserRegisterInDTO(BaseModel):
    name: str
    email: str
    password: str
    role: UserRole

class UserUpdateDTO(BaseModel):
    id: UUID | None = None
    name: str | None = None
    email: str | None = None
    password: str | None = None
    activate: bool | None = None