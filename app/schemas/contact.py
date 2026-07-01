from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models.contact import MessageSource, MessageStatus


class ContactCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    email: EmailStr
    message: str = Field(..., min_length=1, max_length=5000)
    source: MessageSource = MessageSource.CONTACT


class ContactRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    message: str
    source: MessageSource
    status: MessageStatus
    created_at: datetime


class ContactListResponse(BaseModel):
    items: list[ContactRead]
    total: int


class ContactStatusUpdate(BaseModel):
    status: MessageStatus


class ContactSubmitResponse(BaseModel):
    id: int
    message: str = "Thank you! We'll get back to you soon."
