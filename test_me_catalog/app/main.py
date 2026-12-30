from fastapi import FastAPI , HTTPException , status, Depends
from contextlib import asynccontextmanager
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db , engine
from app.models import CatalogModel , Base
from app.schemas import CatalogCreate , CatalogRead


@asynccontextmanager
async def lifespan(*_ : FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)



@app.get("/tovars", response_model=list[CatalogRead])
def all_tovars(db:Session = Depends(get_db)):
    tovars = select(CatalogModel)
    if tovars is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return db.scalars(tovars).all()

@app.post("/tovars", response_model=CatalogRead)
def create_tovar(payload: CatalogCreate , db : Session = Depends(get_db)):
    new_tovar = CatalogModel(name=payload.name, 
                             price=payload.price, 
                             tovar_count=payload.tovar_count)
    db.add(new_tovar)
    db.commit()
    db.refresh(new_tovar)
    return new_tovar

@app.get("/tovars/{product_id}", response_model=CatalogRead)
def get_one_tovar(product_id : str , db : Session = Depends(get_db)):
    tovar = db.get(CatalogModel, product_id)
    if tovar is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return tovar


@app.put("/tovars/{product_id}", response_model= CatalogRead)
def update_tovar(product_id : str , payload: CatalogCreate,  db : Session = Depends(get_db)):
    tovar = db.get(CatalogModel , product_id)
    if tovar is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    tovar.name = payload.name
    tovar.price = payload.price
    tovar.tovar_count = payload.tovar_count
    db.commit()
    return tovar
    

@app.delete("/tovars/{product_id}", response_model=CatalogRead)
def delete_tovar(product_id : str , db : Session = Depends(get_db)):
    tovar = db.get(CatalogModel , product_id)
    if tovar is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    db.delete(tovar)
    db.commit()
    return tovar