from fastapi import APIRouter, Depends
from app.orders import service
from app.orders.schemas import OrderCreate, OrderResponse
from app.orders.models import OrderStatus
from app.config.database import SessionDep
from app.auth.utils import get_current_user, require_role
import uuid


order_router = APIRouter(prefix="/orders", tags=["Orders"])


@order_router.post("/", response_model=OrderResponse, status_code=201)
def create_order(
    data: OrderCreate,
    session: SessionDep,
    current_user: dict = Depends(require_role("buyer"))
):
    return service.create_order(data, current_user["id"], session)


@order_router.patch("/{order_id}/status", response_model=OrderResponse)
def update_order_status(
    order_id: uuid.UUID,
    new_status: OrderStatus,
    session: SessionDep,
    current_user: dict = Depends(get_current_user)
):
    return service.update_order_status(order_id, new_status, session)
