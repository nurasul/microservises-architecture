from sqlalchemy.orm import DeclarativeBase  , Mapped , mapped_column, relationship
from sqlalchemy import String , ForeignKey 
from uuid import uuid4

class Base(DeclarativeBase):
    id : Mapped[str] = mapped_column(String , primary_key=True , default= lambda : str(uuid4()))


class  OrderModel(Base):
    __tablename__ = "orders"
    name : Mapped[str]
    total_amount : Mapped[int]
    status : Mapped[str] = mapped_column(String , default="created")
    items : Mapped[list['OrderItemModel']] = relationship(back_populates='order')

class OrderItemModel(Base):
    __tablename__ = "order_items"
    order_id : Mapped[str] = mapped_column(ForeignKey("orders.id") )
    product_id : Mapped[str]
    quantity : Mapped[int]
    price : Mapped[int]
    order : Mapped["OrderModel"] = relationship(back_populates='items')