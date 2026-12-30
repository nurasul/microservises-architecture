import json
import aio_pika
from aio_pika.abc import AbstractExchange
from aiormq.abc import AbstractChannel 


async def rabbitmq_connection(rabbitmq_url: str):
    return await aio_pika.connect_robust(rabbitmq_url)

async def declare_payment_exchange(channel: AbstractChannel, exchange_name: str):
    return await channel.declare_exchange(exchange_name)

async def publish_payment_message(exchange: AbstractExchange, routing_key: str, message: dict):
    message_body = aio_pika.Message(json.dumps(message).encode())
    await exchange.publish(message_body, routing_key)