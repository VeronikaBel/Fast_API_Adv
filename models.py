#Модели SQLAlchemy

from sqlalchemy import Boolean, DateTime, String, func, Integer, ForeignKey
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

import config

from datetime import datetime



engine = create_async_engine(config.PG_DSN)
Session = async_sessionmaker(bind=engine, expire_on_commit=False)



class Base(DeclarativeBase, AsyncAttrs):
    pass 

class Advertisement(Base):
    __tablename__ = "advertisements"
    

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str]
    description: Mapped[str]
    price: Mapped[float]
    author: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "price": self.price,
            "author": self.author,
            "created_at": self.created_at.isoformat()
        }
        
async def init_orm(): 
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all) 
        
async def close_orm(): 
    await engine.dispose()