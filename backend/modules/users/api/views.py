from ninja import Router

from modules.users.api.dependencies import UserContainer
from modules.users.api.login_schemas import LoginResponse
from modules.users.api.schema import UserIn, UserOut, UserRegisterIn

router = Router()
container = UserContainer()

@router.post('/login/', response=LoginResponse)
def login_user(request, data: UserIn):

    dto = data.to_dto()

    use_case = container.login_user_use_case()

    response = use_case.execute(dto)

    return LoginResponse.from_domain(response)

@router.post('/register/', response=UserOut)
def register_use(request, data: UserRegisterIn):
    dto = data.to_dto()

    use_case = container.register_user_use_case()

    user = use_case.execute(dto)

    return UserOut.from_domain(user)