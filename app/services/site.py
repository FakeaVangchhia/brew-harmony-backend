from sqlalchemy.orm import Session

from app.models import MenuItem, SiteSettings
from app.schemas.site import SiteContact, SiteOwner, SiteRead, SiteStats


def site_settings_to_read(settings: SiteSettings) -> SiteRead:
    return SiteRead(
        tagline=settings.tagline,
        hero_subtitle=settings.hero_subtitle,
        about_title=settings.about_title,
        about_paragraph_1=settings.about_paragraph_1,
        about_paragraph_2=settings.about_paragraph_2,
        owner=SiteOwner(
            name=settings.owner_name,
            title=settings.owner_title,
            image_url=settings.owner_image_url,
        ),
        stats=SiteStats(
            partner_farms=settings.stat_partner_farms,
            avg_altitude=settings.stat_avg_altitude,
            roasting_since=settings.stat_roasting_since,
        ),
        contact=SiteContact(
            address_line_1=settings.address_line_1,
            address_line_2=settings.address_line_2,
            hours_weekday=settings.hours_weekday,
            hours_sunday=settings.hours_sunday,
            phone=settings.phone,
            email=settings.email,
            maps_embed_url=settings.maps_embed_url,
        ),
        menu_note=settings.menu_note,
        updated_at=settings.updated_at,
    )


def get_site_settings(db: Session) -> SiteSettings:
    settings = db.query(SiteSettings).first()
    if not settings:
        raise RuntimeError("Site settings not seeded. Restart the application.")
    return settings
