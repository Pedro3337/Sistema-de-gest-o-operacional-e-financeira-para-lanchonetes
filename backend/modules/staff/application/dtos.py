from datetime import date
from uuid import UUID

from pydantic import BaseModel

from modules.users.domain.role import UserRole
from modules.staff.domain.entity import StaffEntity

class StaffInDTO(BaseModel):
    user_id: UUID
    phone: str
    position: str
    admission_date: date
    is_active: bool
    name: str
    email: str
    password: str
    role: UserRole


class StaffOutDTO(BaseModel):
    id: UUID
    user_id: UUID
    phone: str
    position: str
    admission_date: date
    is_active: bool

    @classmethod
    def from_domain(cls, entity: StaffEntity):
        return cls(
            id=entity.id,
            user_id=entity.user_id,
            phone=entity.phone,
            position=entity.position,
            admission_date=entity.admission_date,
            is_active=entity.is_active
        )

class StaffUpdateDTO(BaseModel):
    phone: str | None = None
    position: str | None = None
    admission_date: date | None = None
    is_active: bool | None = None