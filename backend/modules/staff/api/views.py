import re
from typing import List
from uuid import UUID

from ninja import Router

from modules.staff.api.dependencies import StaffContaienr
from modules.staff.api.schema import StaffIn, StaffOut, StaffUpdate

router = Router()
staff_container = StaffContaienr()

@router.post('/', response=StaffOut)
def register_staff(request, data: StaffIn):
    dto = data.to_dto()

    use_case = staff_container.register_staff_use_case()

    response = use_case.execute(dto)

    return StaffOut.from_domain(response)

@router.get('/', response=List[StaffOut])
def response_all_staff(request):
    use_case = staff_container.response_all_staff_use_case()

    staffs = use_case.execute()

    return [StaffOut.from_domain(staff) for staff in staffs]

@router.put('/{id}/', response=StaffOut)
def update_staff(request, id: UUID, data: StaffUpdate):
    dto = data.to_dto()

    use_case = staff_container.update_staff_use_case()

    response = use_case.execute(id, dto)

    return StaffOut.from_domain(response)


