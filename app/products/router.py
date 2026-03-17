from fastapi import APIRouter, Depends, UploadFile
from app.products import service
from app.products.schemas import CategoryCreate, ProductCreate, CategoryResponse, ProductResponse, ProductImageResponse
from app.config.database import SessionDep
from app.auth.utils import require_role
import uuid


product_router = APIRouter(prefix="/products", tags=["Products"])


@product_router.post("/categories", response_model=CategoryResponse, status_code=201)
def create_category(
    data: CategoryCreate,
    session: SessionDep,
    current_user: dict = Depends(require_role("admin"))
):
    return service.create_category(data, session)


@product_router.post("/", response_model=ProductResponse, status_code=201)
def create_product(
    data: ProductCreate,
    session: SessionDep,
    current_user: dict = Depends(require_role("store_owner"))
):
    return service.create_product(data, current_user["id"], session)


@product_router.post("/{product_id}/images", response_model=ProductImageResponse, status_code=201)
async def upload_product_image(
    product_id: uuid.UUID,
    file: UploadFile,
    session: SessionDep,
    is_primary: bool = False,
    current_user: dict = Depends(require_role("store_owner"))
):
    return await service.upload_product_image(product_id, file, is_primary, session)