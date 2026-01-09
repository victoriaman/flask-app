from pydantic import BaseModel

from schemas.user_response import UserResponse
from schemas.page_meta_response import PageMeta

class UserListResponse(BaseModel):
    data: list[UserResponse]
    pagination: PageMeta