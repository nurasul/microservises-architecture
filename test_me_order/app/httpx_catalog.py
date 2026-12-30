import httpx
from fastapi import HTTPException ,status

class CatalogClient:
    def __init__(self, base_url: str, timeout: int = 7):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    async def get_product(self, product_id: str):
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(f"{self.base_url}/tovars/{product_id}")
            if response.status_code == 404:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
            return  response.json()