from fastapi import FastAPI , HTTPException , status, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession 
from contextlib import asynccontextmanager
from sqlalchemy import select
import asyncio
import uuid

from app.database import get_db , engine
from app.models import Base , PaymentModel
from app.shemas import PaymentCreateSchema , PaymentReadSchema
from app.rabbitmq import declare_payment_exchange , rabbitmq_connection, publish_payment_message
from app.config import settings



@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    rabbitmq_channel = await rabbitmq_connection(settings.rabbitmq_url)
    channel = await rabbitmq_channel.channel()
    app.state.payment_exchange = await declare_payment_exchange(channel, settings.payment_exchange_name)

    yield


app = FastAPI(lifespan=lifespan)


@app.get("/payments" , response_model=list[PaymentReadSchema])
async def get_payments(db: AsyncSession = Depends(get_db)):
    payments =  select(PaymentModel)
    return (await db.scalars(payments)).all()


@app.post("/payments" , response_model=PaymentReadSchema)
async def create_payment( request : Request,
                        payload: PaymentCreateSchema,
                        db: AsyncSession = Depends(get_db)):
    await asyncio.sleep(4)
    payment = PaymentModel(
        order_id=payload.order_id,
        amount=payload.amount,
        status="paid"
    )
    db.add(payment)
    await db.commit()
    await db.refresh(payment)

    event = {
        "event_id": str(uuid.uuid4()),
        "order_id": payment.order_id,
        "amount": payment.amount,
        "status": 'success'
    }

    await publish_payment_message(
        exchange=request.app.state.payment_exchange,
        routing_key=settings.payment_success_routing_key,
        message=event
    )
    return  payment