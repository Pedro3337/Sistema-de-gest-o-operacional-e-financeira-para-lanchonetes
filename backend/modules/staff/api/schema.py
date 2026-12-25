from datetime import date
from uuid import UUID

from ninja import Schema

from modules.staff.application.dtos import StaffInDTO, StaffUpdateDTO
from modules.users.domain.role import UserRole


class StaffIn(Schema):
    user_id: UUID
    phone: str
    position: str
    admission_date: date
    is_active: bool
    name: str
    email: str
    password: str
    role: UserRole

    def to_dto(self):
        return StaffInDTO(
            user_id=self.user_id,
            phone=self.phone,
            position=self.position,
            admission_date=self.admission_date,
            is_active=self.is_active,
            name=self.name,
            email=self.email,
            password=self.password,
            role=self.role
        )

class StaffOut(Schema):
    id: UUID
    user_id: UUID
    phone: str
    position: str
    admission_date: date
    is_active: bool

    @classmethod
    def from_domain(cls, dto):
        return cls(
            id=dto.id,
            user_id=dto.user_id,
            phone=dto.phone,
            position=dto.position,
            admission_date=dto.admission_date,
            is_active=dto.is_active
        )

class StaffUpdate(Schema):
    phone: str | None = None
    position: str | None = None
    admission_date: date | None = None
    is_active: bool | None = None

    def to_dto(self):
        return StaffUpdateDTO(
            phone=self.phone,
            position=self.position,
            admission_date=self.admission_date,
            is_active=self.is_active
        )