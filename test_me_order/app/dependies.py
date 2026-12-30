from app.httpx_catalog import CatalogClient
from app.config import settings


async def test_me_catalog_product(product_id : str):
    responce = CatalogClient(settings.test_catalog_service_url ,settings.http_timeout_seconds)
    return  await responce.get_product(product_id)
