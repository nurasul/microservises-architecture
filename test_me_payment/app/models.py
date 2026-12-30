from sqlalchemy.orm import DeclarativeBase , Mapped , mapped_column
from sqlalchemy import String 
from uuid import uuid4

class Base(DeclarativeBase):
    id : Mapped[str] = mapped_column(String , primary_key=True , default= lambda : str(uuid4()))


class PaymentModel(Base):
    __tablename__ = "payments"

    order_id : Mapped[str]
    amount : Mapped[int]
    status : Mapped[str]