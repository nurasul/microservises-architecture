import httpx
from fastapi import HTTPException , status
from typing import Any

async def request_service(
        method : str,
        url : str,
        json_body : Any | None = None,
        headers : dict | None = None
):
    async with httpx.AsyncClient() as client:
        try:
            responce = await client.request(method,url, json = json_body, headers=headers)
        except httpx.RequestError as e:
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                                detail=e.request.url)
    if responce.status_code >= 400 :
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                            detail=responce.json())

    return responce.json()