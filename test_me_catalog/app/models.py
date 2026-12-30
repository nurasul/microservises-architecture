from sqlalchemy.orm import DeclarativeBase , Mapped , mapped_column
from sqlalchemy import String 
from uuid import uuid4


class Base(DeclarativeBase):
    id : Mapped[str] = mapped_column(String,primary_key=True, default=lambda : str(uuid4()))

class CatalogModel(Base):
    __tablename__ = "test_catalog"
    name : Mapped[str]
    price : Mapped[int]
    tovar_count : Mapped[int]