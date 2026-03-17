from fastapi import FastAPI
from app.config.database import SessionDep, check_db_connection
from contextlib import asynccontextmanager
from app.auth.router import auth_router
from app.stores.router import store_router
from app.products.router import product_router
from app.orders.router import order_router 
from app.reviews.router import review_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Server starting up")
    check_db_connection()
    yield
    print("Server shutting down")


app = FastAPI(lifespan=lifespan)

app.include_router(auth_router)
app.include_router(store_router)
app.include_router(product_router)
app.include_router(order_router)             
app.include_router(review_router)


@app.get("/")
def read_root():
    return {"Server": "Up and running"}
