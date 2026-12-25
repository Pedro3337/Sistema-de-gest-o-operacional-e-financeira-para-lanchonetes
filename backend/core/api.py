from ninja import NinjaAPI

from modules.users.api.views import router as user_router
from modules.staff.api.views import router as staff_router

api = NinjaAPI()

api.add_router('/users/', user_router, tags=['Users'])
api.add_router('/staff/', staff_router, tags=['Staff'])