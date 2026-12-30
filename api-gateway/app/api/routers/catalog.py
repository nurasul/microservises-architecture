from fastapi import APIRouter 

from app.config import settings
from app.api_client_httpx import request_service
from app.schemas import CatalogCreate 

router = APIRouter(prefix="/tovars",tags=["tovars"])



@router.get("")
async def all_tovars():
    user = await request_service(method="GET",
                           url=f"{settings.TEST_CATALOG_SERVICE_URL}/tovars")
    return user

@router.post("")
async def create_tovar(payload: CatalogCreate ):
    resalt = await request_service(method="POST",
                           url=f"{settings.TEST_CATALOG_SERVICE_URL}/tovars",
                           json_body=payload.model_dump(mode="json"))
    return resalt

@router.get("/{product_id}")
async def get_one_tovar(product_id : str ):
    resalt = await request_service(method="GET",
                           url=f"{settings.TEST_CATALOG_SERVICE_URL}/tovars/{product_id}")
    return resalt

@router.put("/{product_id}")
async def update_tovar(product_id : str , payload: CatalogCreate):
    resalt = await request_service(method="PUT",
                           url=f"{settings.TEST_CATALOG_SERVICE_URL}/tovars/{product_id}",
                           json_body=payload.model_dump(mode="json"))
    return resalt

@router.delete("/{product_id}")
async def delete_tovar(product_id : str ):
    resalt = await request_service(method="DELETE",
                           url=f"{settings.TEST_CATALOG_SERVICE_URL}/tovars/{product_id}")
    return resalt