from dependency_injector import providers, containers

from modules.users.application.use_cases import LoginUserUseCase, RegisterUserUseCase
from modules.users.infracstruture.repository import UserRepository

class UserContainer(containers.DeclarativeContainer):
    user_repo = providers.Factory(UserRepository)

    login_user_use_case = providers.Factory(
        LoginUserUseCase, user_repo = user_repo
    )

    register_user_use_case = providers.Factory(
        RegisterUserUseCase, user_repo = user_repo
    )
