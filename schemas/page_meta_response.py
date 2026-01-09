from pydantic import BaseModel

class PageMeta(BaseModel):
    page: int
    size: int
    total_items: int
    total_pages: int