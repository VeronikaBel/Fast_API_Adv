#Pydantic схемы для моделей

from datetime import datetime
from pydantic import BaseModel, Field
from typing import Literal

class AdvBase(BaseModel):
    title: str
    description: str
    price: float
    author: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    

class AdvCreate(AdvBase):
    pass 

class AdvUpdate(AdvBase):
    class Config:
        from_attributes = True
    
class Adv(AdvBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True