from dataclasses import dataclass,field
from datetime import datetime
from uuid import UUID, uuid4
import uuid

from modules.users.domain.role import UserRole

@dataclass
class UserEntity:
    id: UUID = field(default_factory=uuid4)
    name: str = field(default_factory=uuid)
    email: str = field(default='')
    password: str = field(default='')
    role: str = field(default=UserRole)
    is_actived: bool = field(default=True)
    date_created: datetime = field(default_factory=datetime.now)