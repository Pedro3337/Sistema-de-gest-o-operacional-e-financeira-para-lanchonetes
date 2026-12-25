from dataclasses import dataclass,field
from datetime import date
from uuid import UUID, uuid4

@dataclass
class StaffEntity:
    id: UUID = field(default_factory=uuid4)
    user_id: UUID = field(default=None)
    phone: str = field(default='')
    position: str = field(default='')
    admission_date: date = field(default_factory=date)
    is_active: bool = field(default=True)

    def change_phone(self, phone: str):
        self.phone = phone

    def change_position(self, position: str):
        self.position = position

    def admission_change(self, admission_date: str):
        self.admission_date = admission_date

    def is_active_change(self, is_active: bool):
        self.is_active = is_active

        