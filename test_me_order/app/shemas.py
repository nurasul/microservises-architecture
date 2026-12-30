from pydantic import BaseModel , ConfigDict


class OrderCreateSchema(BaseModel):
    name : str
    items : list['OrderItemCreateSchema']


class OrderItemCreateSchema(BaseModel):

    product_id : str
    quantity : int

class OrderReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : str
    name : str
    total_amount : int
    status : str
    items : list['OrderItemReadSchema']

class OrderItemReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : str
    order_id : str
    product_id : str
    price : int 
    quantity : int