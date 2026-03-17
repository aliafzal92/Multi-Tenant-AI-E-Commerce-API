from fastapi import APIRouter, Depends
from app.stores.schemas import StoreApplicationCreate, StoreApplicationResponse
from app.config.database import SessionDep
from app.auth.utils import get_current_user, require_role
from app.stores import service
import uuid


store_router = APIRouter(prefix="/stores", tags=["Stores"])


@store_router.post("/apply", response_model=StoreApplicationResponse, status_code=201)
def apply_for_store(
    data: StoreApplicationCreate,
    current_user: dict = Depends(get_current_user),
    session: SessionDep = None
):
    return service.apply_for_store(data, current_user["id"], session)


@store_router.patch("/applications/{application_id}/approve", response_model=StoreApplicationResponse)
def approve_application(
    application_id: uuid.UUID,
    current_user: dict = Depends(require_role("admin")),
    session: SessionDep = None
):
    return service.approve_application(application_id, session)


@store_router.patch("/applications/{application_id}/reject", response_model=StoreApplicationResponse)
def reject_application(
    application_id: uuid.UUID,
    current_user: dict = Depends(require_role("admin")),
    session: SessionDep = None
):
    return service.reject_application(application_id, session)