from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import require_admin
from app.schemas.site import SiteRead, SiteUpdate
from app.services.site import get_site_settings, site_settings_to_read

router = APIRouter(prefix="/site", tags=["site"])


@router.get("", response_model=SiteRead)
def get_site(db: Session = Depends(get_db)) -> SiteRead:
    settings = get_site_settings(db)
    return site_settings_to_read(settings)


@router.patch("", response_model=SiteRead, dependencies=[Depends(require_admin)])
def update_site(payload: SiteUpdate, db: Session = Depends(get_db)) -> SiteRead:
    settings = get_site_settings(db)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(settings, key, value)
    db.commit()
    db.refresh(settings)
    return site_settings_to_read(settings)
