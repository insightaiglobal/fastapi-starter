from typing import Generic, TypeVar
from pydantic import BaseModel


T = TypeVar("T")


class BaseListResponse(BaseModel, Generic[T]):
    items: list[T]
    total_pages: int
    current_page: int
