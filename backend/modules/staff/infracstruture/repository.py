from turtle import pos
from typing import List
from uuid import UUID

from django.conf.locale import en

from modules.users.infracstruture.models import User
from modules.staff.domain.entity import StaffEntity
from modules.staff.infracstruture.models import Staff

class StaffRepository():
    def save(self, entity: StaffEntity) -> StaffEntity:
        Staff.objects.update_or_create(
            id=entity.id,
            defaults={
                'user': User.objects.get(id=entity.user_id),
                'phone': entity.phone,
                'position': entity.position,
                'admission_date': entity.admission_date,
                'is_active': entity.is_active
            }
        )

        return entity

    def find_by_id(self, id: UUID) -> StaffEntity:
        try:
            return self._to_model(Staff.objects.get(id=id))
        except Staff.DoesNotExist:
            return None

    def list_all_staff(self) -> List[StaffEntity]:
        try:
            return [self._to_model(staff) for staff in Staff.objects.all()]
        except Staff.DoesNotExist:
            return None

    def _to_model(self, model: Staff) -> StaffEntity:
        return StaffEntity(
            id=model.id,
            user_id=model.user.id,
            phone=model.phone,
            position=model.position,
            admission_date=model.admission_date,
            is_active=model.is_active
        )