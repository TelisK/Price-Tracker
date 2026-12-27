from database import Base
from sqlalchemy import (
    Column, Integer, String, Boolean, ForeignKey, DateTime, DECIMAL)
from sqlalchemy.sql import func


# Database

class ProductModel(Base):
    __tablename__ = 'product_models'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    model = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    # maybe ask the llm to provide also the type?

class StoreDetails(Base):
    __tablename__ = 'store_details'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    product_model_id = Column(Integer, ForeignKey('product_models.id', ondelete='CASCADE'), nullable=False)
    store = Column(String, nullable=False)
    price = Column(DECIMAL, nullable=False)
    url = Column(String, nullable=False)
    availability = Column(String, nullable=False)

class PriceUpdate(Base):
    __tablename__ = 'price_update'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    store_details_id = Column(Integer, ForeignKey('store_details.id', ondelete='CASCADE'), nullable=False)
    price_update = Column(Boolean, nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now())