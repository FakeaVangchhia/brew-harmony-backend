from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class MenuItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    description: str = Field(..., min_length=1)
    price: int = Field(..., ge=0)
    sort_order: int = 0
    is_available: bool = True


class MenuItemCreate(MenuItemBase):
    pass


class MenuItemUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=120)
    description: str | None = Field(None, min_length=1)
    price: int | None = Field(None, ge=0)
    sort_order: int | None = None
    is_available: bool | None = None


class MenuItemRead(MenuItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


class MenuListResponse(BaseModel):
    items: list[MenuItemRead]
    total: int
