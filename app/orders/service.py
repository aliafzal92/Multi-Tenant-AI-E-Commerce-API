import uuid
from decimal import Decimal
from fastapi import HTTPException
from sqlmodel import Session
from app.orders.models import Order, OrderItem, OrderStatus
from app.orders.schemas import OrderCreate
from app.products.models import Product


def create_order(data: OrderCreate, buyer_id: str, session: Session) -> Order:

    total_price = Decimal("0")
    order_items = []

    # 1. Validate all products and calculate total
    for item in data.items:
        product = session.get(Product, item.product_id)

        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        if not product.is_active:
            raise HTTPException(status_code=400, detail=f"{product.name} is no longer available")
        if product.stock < item.quantity:
            raise HTTPException(status_code=400, detail=f"Not enough stock for {product.name}")

        total_price += product.price * item.quantity
        order_items.append((product, item.quantity))

    # 2. Create the order
    order = Order(
        buyer_id=buyer_id,
        total_price=total_price
    )
    session.add(order)
    session.flush()   # ← gets order.id without committing

    # 3. Create order items + reduce stock
    for product, quantity in order_items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=quantity,
            unit_price=product.price   # price snapshot
        )
        session.add(order_item)
        product.stock -= quantity      # reduce stock

    session.commit()
    session.refresh(order)
    return order


def update_order_status(order_id: uuid.UUID, new_status: OrderStatus, session: Session) -> Order:
    order = session.get(Order, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = new_status
    session.commit()
    session.refresh(order)
    return order
