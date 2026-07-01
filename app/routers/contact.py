from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import require_admin
from app.models import ContactMessage, MessageStatus
from app.schemas.contact import (
    ContactCreate,
    ContactListResponse,
    ContactRead,
    ContactStatusUpdate,
    ContactSubmitResponse,
)

router = APIRouter(prefix="/contact", tags=["contact"])


@router.post("", response_model=ContactSubmitResponse, status_code=status.HTTP_201_CREATED)
def submit_contact(payload: ContactCreate, db: Session = Depends(get_db)) -> ContactSubmitResponse:
    message = ContactMessage(**payload.model_dump())
    db.add(message)
    db.commit()
    db.refresh(message)
    return ContactSubmitResponse(id=message.id)


@router.get("/messages", response_model=ContactListResponse, dependencies=[Depends(require_admin)])
def list_messages(
    status_filter: MessageStatus | None = Query(None, alias="status"),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> ContactListResponse:
    query = db.query(ContactMessage)
    if status_filter:
        query = query.filter(ContactMessage.status == status_filter)

    total = query.count()
    items = query.order_by(ContactMessage.created_at.desc()).offset(offset).limit(limit).all()
    return ContactListResponse(items=items, total=total)


@router.get("/messages/{message_id}", response_model=ContactRead, dependencies=[Depends(require_admin)])
def get_message(message_id: int, db: Session = Depends(get_db)) -> ContactMessage:
    message = db.get(ContactMessage, message_id)
    if not message:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")
    return message


@router.patch("/messages/{message_id}", response_model=ContactRead, dependencies=[Depends(require_admin)])
def update_message_status(
    message_id: int,
    payload: ContactStatusUpdate,
    db: Session = Depends(get_db),
) -> ContactMessage:
    message = db.get(ContactMessage, message_id)
    if not message:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")

    message.status = payload.status
    db.commit()
    db.refresh(message)
    return message
