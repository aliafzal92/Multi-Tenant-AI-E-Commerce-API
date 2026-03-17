import uuid
import cloudinary
import cloudinary.uploader
import os
from decimal import Decimal
from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select
from app.products.models import Category, Product, ProductImage
from app.products.schemas import CategoryCreate, ProductCreate
from app.stores.models import Store
from dotenv import load_dotenv

load_dotenv()

cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key=os.getenv("CLOUDINARY_API_KEY"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET")
)


def create_category(data: CategoryCreate, session: Session) -> Category:
    category = Category(name=data.name, description=data.description)
    session.add(category)
    session.commit()
    session.refresh(category)
    return category


def create_product(data: ProductCreate, store_owner_id: str, session: Session) -> Product:
    # Find the store that belongs to this owner
    store = session.exec(select(Store).where(Store.owner_id == store_owner_id)).first()
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")
    product = Product(
        store_id=store.id,
        category_id=data.category_id,
        name=data.name,
        description=data.description,
        price=data.price,
        stock=data.stock
    )
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


async def upload_product_image(product_id: uuid.UUID, file: UploadFile, is_primary: bool, session: Session) -> ProductImage:
    contents = await file.read()
    result = cloudinary.uploader.upload(contents, folder="products")
    image = ProductImage(
        product_id=product_id,
        image_url=result["secure_url"],
        is_primary=is_primary
    )
    session.add(image)
    session.commit()
    session.refresh(image)
    return image