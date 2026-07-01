from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SiteStats(BaseModel):
    partner_farms: str
    avg_altitude: str
    roasting_since: str


class SiteOwner(BaseModel):
    name: str
    title: str
    image_url: str = ""


class SiteContact(BaseModel):
    address_line_1: str
    address_line_2: str
    hours_weekday: str
    hours_sunday: str
    phone: str
    email: str
    maps_embed_url: str


class SiteRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    tagline: str
    hero_subtitle: str
    about_title: str
    about_paragraph_1: str
    about_paragraph_2: str
    owner: SiteOwner
    stats: SiteStats
    contact: SiteContact
    menu_note: str
    updated_at: datetime


class SiteUpdate(BaseModel):
    tagline: str | None = Field(None, max_length=255)
    hero_subtitle: str | None = None
    about_title: str | None = Field(None, max_length=255)
    about_paragraph_1: str | None = None
    about_paragraph_2: str | None = None
    owner_name: str | None = Field(None, max_length=120)
    owner_title: str | None = Field(None, max_length=255)
    owner_image_url: str | None = Field(None, max_length=512)
    stat_partner_farms: str | None = Field(None, max_length=32)
    stat_avg_altitude: str | None = Field(None, max_length=32)
    stat_roasting_since: str | None = Field(None, max_length=32)
    address_line_1: str | None = Field(None, max_length=255)
    address_line_2: str | None = Field(None, max_length=255)
    hours_weekday: str | None = Field(None, max_length=255)
    hours_sunday: str | None = Field(None, max_length=255)
    phone: str | None = Field(None, max_length=32)
    email: str | None = Field(None, max_length=255)
    maps_embed_url: str | None = Field(None, max_length=512)
    menu_note: str | None = None
