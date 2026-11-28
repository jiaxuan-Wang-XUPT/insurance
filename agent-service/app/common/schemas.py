
from typing import Generic, List, TypeVar
from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    model_config =  ConfigDict(from_attributes=True)

# 定义一个通用泛型
T = TypeVar("T")

class PageResult(BaseModel, Generic[T]):
    """
    通用分页结果
    """

    items: List[T]
    page: int
    page_size: int
    total: int













