from modules.users.application.dtos import UserInDTO, UserOutDTO, UserRegisterInDTO, UserResponseDTO
from modules.users.domain.entities import UserEntity
from modules.users.domain.repositories import IUserRepository
from services.auth.jwt_service import JWTService
from services.hash_service import HashPasswordService


class LoginUserUseCase:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo
        self.jwt = JWTService()
        self.hash_service = HashPasswordService()

    def execute(self, dto: UserInDTO) -> UserOutDTO:
        user = self.user_repo.find_by_email(dto.email)

        if not user:
            raise Exception('User not found')

        if self.hash_service.encode_password(dto.password, user.password):
            token = self.jwt.create_access_token(user)

            return UserResponseDTO(
                user=UserOutDTO.from_domain(user),
                acess_token=token
            )

class RegisterUserUseCase:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo
        self.hash_service = HashPasswordService()

    def execute(self, dto: UserRegisterInDTO):
        if self.user_repo.very_exists_by_email(dto.email):
            raise Exception('Email already register')

        hash_password = self.hash_service.hash_password(dto.password)

        user_entity = UserEntity(
            name = dto.name,
            email = dto.email,
            password = hash_password,
            role = dto.role
        )

        user = self.user_repo.save(user_entity)

        return UserOutDTO.from_domain(user)