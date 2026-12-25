from uuid import UUID

from modules.staff.application.dtos import StaffInDTO, StaffOutDTO, StaffUpdateDTO
from modules.staff.domain.entity import StaffEntity
from modules.staff.domain.entities import IStaffRepository
from modules.users.domain.entities import UserEntity
from modules.users.domain.repositories import IUserRepository
from services.hash_service import HashPasswordService

from django.db import transaction

class RegisterStaffUseCase:
    def __init__(self, staff_repo: IStaffRepository, user_repo: IUserRepository):
        self.staff_repo = staff_repo
        self.user_repo = user_repo
        self.hash_service = HashPasswordService()

    @transaction.atomic
    def execute(self, dto: StaffInDTO):

        hash_password = self.hash_service.hash_password(dto.password)
        
        user_entity = UserEntity(
            name = dto.name,
            email = dto.email,
            password = hash_password,
            role = dto.role
        )

        self.user_repo.save(user_entity)

        staff_entity = StaffEntity(
            user_id=dto.user_id,
            phone=dto.phone,
            position=dto.position,
            admission_date=dto.admission_date,
            is_active=dto.is_active
        )

        staff = self.staff_repo.save(staff_entity)

        return StaffOutDTO.from_domain(staff)

class ResponseAllStaffUseCase:
    def __init__(self, staff_repo: IStaffRepository):
        self.staff_repo = staff_repo

    def execute(self):
        staffs = self.staff_repo.list_all_staff()

        return [StaffOutDTO.from_domain(staff) for staff in staffs]
    
class UpdateStaffUseCase:
    def __init__(self, staff_repo: IStaffRepository):
        self.staff_repo = staff_repo

    def execute(self,id: UUID, dto: StaffUpdateDTO):
        staff = self.staff_repo.find_by_id(id)

        if not staff:
            raise Exception('Staff not user')

        if (dto.phone):
            staff.change_phone(dto.phone)

        if (dto.position):
            staff.change_position(dto.position)

        if (dto.admission_date):
            staff.admission_change(dto.admission_date)

        staff.is_active_change(dto.is_active)

        return StaffOutDTO.from_domain(self.staff_repo.save(staff))

        