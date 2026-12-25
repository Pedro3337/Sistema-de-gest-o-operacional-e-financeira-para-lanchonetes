from abc import ABC, abstractmethod
from typing import List
from uuid import UUID

from modules.staff.domain.entity import StaffEntity
from modules.staff.infracstruture.models import Staff

class IStaffRepository(ABC):
    @abstractmethod
    def save(self, entity: StaffEntity) -> StaffEntity:
        ...

    @abstractmethod
    def find_by_id(self, id: UUID) -> StaffEntity:
        ...

    @abstractmethod
    def list_all_staff(self, ) -> List[StaffEntity]:
        ...

    @abstractmethod
    def _to_model(self, model: Staff) -> Staff:
        ...