from sqlalchemy import Column, Integer, String, Text, Boolean
from .database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(150), nullable=False)

    description = Column(Text, nullable=True)

    price = Column(Integer, nullable=False)

    category = Column(String(100), nullable=False)

    image = Column(String(255), nullable=True)

    stock = Column(Integer, default=0)

    active = Column(Boolean, default=True)