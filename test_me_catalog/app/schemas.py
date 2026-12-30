from pydantic import BaseModel, ConfigDict


class CatalogCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name : str 
    price : int 
    tovar_count : int

class CatalogRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : str
    name : str 
    price : int 
    tovar_count : int