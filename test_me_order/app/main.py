from fastapi import FastAPI , HTTPException , status , Depends
from contextlib import asynccontextmanager
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db , engine
from app.models import Base , OrderModel , OrderItemModel
from app.shemas import OrderCreateSchema , OrderReadSchema 
            
from app.dependies  import test_me_catalog_product
from app.rabbitmq import rabbitmq_connection , start_payment_consumer


@asynccontextmanager
async def lifespan(app : FastAPI):
    Base.metadata.create_all(bind=engine)
    connection = await rabbitmq_connection()
    await start_payment_consumer(connection)
    try:
        yield
    finally:
        await connection.close()

    yield


app = FastAPI(lifespan=lifespan)


@app.get("/orders" , response_model=list[OrderReadSchema])
async def get_all(db: Session = Depends(get_db)):
    order =  select(OrderModel)
    return  db.scalars(order).all()


@app.post("/orders", response_model=OrderReadSchema)
async def create_order(payload: OrderCreateSchema, db: Session = Depends(get_db)):
    order_items = []
    total_amount = 0
    for item in payload.items:
        product = await test_me_catalog_product(item.product_id)
        order_items.append(
            OrderItemModel(
                product_id=product["id"],
                price = product["price"],
                quantity=item.quantity
            )
        )
        total_amount+=sum([item.quantity * product["price"]])

    order = OrderModel(
        name=payload.name,
        total_amount = total_amount,
        items=order_items
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    return  order