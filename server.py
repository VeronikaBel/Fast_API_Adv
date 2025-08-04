#Основная логика FastAPI

from fastapi import FastAPI, HTTPException, Query, Path
from sqlalchemy.sql.expression import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.future import select as future_select
from typing import List

from models import Advertisement
from lifespan import lifespan
from schemas import Adv, AdvCreate, AdvUpdate
from dependancy import SessionDependency
import models

app = FastAPI(
    tittle="FastApi Advertisements",
    description="crud service for advertisements.",
    lifespan=lifespan
)


#поиск по  названию
@app.get("/advertisement/", response_model=List[Adv])  
async def read_ads(session: SessionDependency, title: str):
    query = select(models.Advertisement).where(models.Advertisement.title ==title).limit(100)
    result = await session.execute(query)         
    return result.scalars().all()
    

#поиск по id
@app.get("/advertisement/{advertisement_id}", response_model=Adv)
async def read_ad(advertisement_id: int, session: SessionDependency):
    query = select(models.Advertisement).where(models.Advertisement.id == advertisement_id)
    result = await session.execute(query)
    ad = result.scalar_one_or_none()
    if not ad:
        raise HTTPException(404, f"Advertisement {advertisement_id} not found")
    return ad


#создание нового объявления
@app.post("/advertisement/", response_model=Adv)
async def create_adv(adv_create: AdvCreate, session: SessionDependency):
    new_adv = Advertisement(**adv_create.model_dump())
    try:
        session.add(new_adv)
        await session.commit()
        await session.refresh(new_adv)
        return new_adv
    except IntegrityError:
        await session.rollback()
        raise HTTPException(400, f"Failed to create advertisement")
    
    
#обновление объявления
@app.patch("/advertisement/{advertisement_id}, response_model=Adv")
async def update_adv(advertisement_id: int, adv_update: AdvUpdate, session: SessionDependency):
    existing_adv = await session.get(Advertisement, advertisement_id)
    if not existing_adv:
        raise HTTPException(404, f"Advertisement {advertisement_id} wasn't found")
    updated_data = adv_update.model_dump(exclude_unset=True)
    for key,value in updated_data.items():
        setattr(existing_adv, key, value)
    await session.commit()
    await session.refresh(existing_adv)
    return existing_adv


#удаление объявления
@app.delete("/advertisement/{advertisement_id}")
async def delete_adv(advertisement_id: int, session: SessionDependency):
    adv_to_delete = await session.get(Advertisement, advertisement_id)
    if not adv_to_delete:
        raise HTTPException(404, f"Advertisement {advertisement_id} wasn't found") 
    await session.delete(adv_to_delete)
    await session.commit()
    return {"message": f"Your advertisement {advertisement_id} has been deleted"}