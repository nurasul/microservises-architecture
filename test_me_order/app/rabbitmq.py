import aio_pika
import json

from aio_pika.abc import AbstractRobustConnection, AbstractIncomingMessage

from app.config import settings
from app.database import SessionLocal
from app.models import OrderModel


async def rabbitmq_connection() -> AbstractRobustConnection:
    return await aio_pika.connect_robust(settings.rabbitmq_url)


async def handle_payment_message(message: AbstractIncomingMessage):
    async with message.process():
        event = json.loads(message.body.decode("utf-8"))
        with SessionLocal() as db:
            order = db.get(OrderModel, event["order_id"])
            order.status = "SUCCESS"
            db.commit()
            db.refresh(order)


async def start_payment_consumer(
    connection: AbstractRobustConnection
):
    channel = await connection.channel()

    exchange = await channel.declare_exchange(
        name=settings.payment_exchange_name,
        type=aio_pika.ExchangeType.DIRECT
    )

    queue = await channel.declare_queue(
        name=settings.payment_queue_name
    )

    await queue.bind(
        exchange,
        routing_key=settings.payment_success_routing_key
    )

    await queue.consume(handle_payment_message)

    return channel
