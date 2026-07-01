from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import require_admin
from app.models import MenuItem
from app.schemas.menu import MenuItemCreate, MenuItemRead, MenuItemUpdate, MenuListResponse

router = APIRouter(prefix="/menu", tags=["menu"])


@router.get("", response_model=MenuListResponse)
def list_menu_items(
    available_only: bool = Query(True, description="Return only available items"),
    db: Session = Depends(get_db),
) -> MenuListResponse:
    query = db.query(MenuItem)
    if available_only:
        query = query.filter(MenuItem.is_available.is_(True))
    items = query.order_by(MenuItem.sort_order, MenuItem.id).all()
    return MenuListResponse(items=items, total=len(items))


@router.get("/{item_id}", response_model=MenuItemRead)
def get_menu_item(item_id: int, db: Session = Depends(get_db)) -> MenuItem:
    item = db.get(MenuItem, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found")
    return item


@router.post("", response_model=MenuItemRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_admin)])
def create_menu_item(payload: MenuItemCreate, db: Session = Depends(get_db)) -> MenuItem:
    existing = db.query(MenuItem).filter(MenuItem.name == payload.name).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Menu item with this name already exists")

    item = MenuItem(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.patch("/{item_id}", response_model=MenuItemRead, dependencies=[Depends(require_admin)])
def update_menu_item(item_id: int, payload: MenuItemUpdate, db: Session = Depends(get_db)) -> MenuItem:
    item = db.get(MenuItem, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found")

    updates = payload.model_dump(exclude_unset=True)
    if "name" in updates and updates["name"] != item.name:
        conflict = db.query(MenuItem).filter(MenuItem.name == updates["name"]).first()
        if conflict:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Menu item with this name already exists")

    for key, value in updates.items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_admin)])
def delete_menu_item(item_id: int, db: Session = Depends(get_db)) -> None:
    item = db.get(MenuItem, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found")
    db.delete(item)
    db.commit()
