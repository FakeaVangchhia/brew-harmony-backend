from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class SiteSettings(Base):
    """Singleton row holding café business info and about content."""

    __tablename__ = "site_settings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    # Hero / branding
    tagline: Mapped[str] = mapped_column(String(255), nullable=False)
    hero_subtitle: Mapped[str] = mapped_column(Text, nullable=False)

    # About
    about_title: Mapped[str] = mapped_column(String(255), nullable=False)
    about_paragraph_1: Mapped[str] = mapped_column(Text, nullable=False)
    about_paragraph_2: Mapped[str] = mapped_column(Text, nullable=False)
    owner_name: Mapped[str] = mapped_column(String(120), nullable=False)
    owner_title: Mapped[str] = mapped_column(String(255), nullable=False)
    owner_image_url: Mapped[str] = mapped_column(String(512), nullable=False, default="")

    # Stats
    stat_partner_farms: Mapped[str] = mapped_column(String(32), nullable=False)
    stat_avg_altitude: Mapped[str] = mapped_column(String(32), nullable=False)
    stat_roasting_since: Mapped[str] = mapped_column(String(32), nullable=False)

    # Visit / contact
    address_line_1: Mapped[str] = mapped_column(String(255), nullable=False)
    address_line_2: Mapped[str] = mapped_column(String(255), nullable=False)
    hours_weekday: Mapped[str] = mapped_column(String(255), nullable=False)
    hours_sunday: Mapped[str] = mapped_column(String(255), nullable=False)
    phone: Mapped[str] = mapped_column(String(32), nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False)
    maps_embed_url: Mapped[str] = mapped_column(String(512), nullable=False)

    # Menu section note
    menu_note: Mapped[str] = mapped_column(Text, nullable=False)

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
