from dependency_injector import containers, providers

from modules.staff.application.use_case import RegisterStaffUseCase, ResponseAllStaffUseCase, UpdateStaffUseCase
from modules.staff.infracstruture.repository import StaffRepository
from modules.users.infracstruture.repository import UserRepository

class StaffContaienr(containers.DeclarativeContainer):
    staff_repo = providers.Factory(StaffRepository)
    user_repo = providers.Factory(UserRepository)

    register_staff_use_case = providers.Factory(
        RegisterStaffUseCase, staff_repo = staff_repo, user_repo = user_repo
    )

    response_all_staff_use_case = providers.Factory(
        ResponseAllStaffUseCase, staff_repo = staff_repo
    )

    update_staff_use_case = providers.Factory(
        UpdateStaffUseCase, staff_repo = staff_repo
    )