
from fastapi import APIRouter , Depends

from app.config import settings
from app.api_client_httpx import request_service
from app.schemas import OrderCreateSchema 
from app.auth import get_current_user , CurrentUser

router = APIRouter(prefix="/orders",tags=["orders"])



@router.get("")
async def get_all():
    return  await request_service(method="GET",
                                  url=f"{settings.TEST_ORDER_SERVICE_URL}/orders")


@router.post("")
async def create_order(payload: OrderCreateSchema, 
                       user : CurrentUser = Depends(get_current_user)):
    order_payload = payload.model_dump()
    order_payload["id"] = user.id
    return  await request_service(method="POST",
                                  url=f"{settings.TEST_ORDER_SERVICE_URL}/orders",
                                  json_body=order_payload)