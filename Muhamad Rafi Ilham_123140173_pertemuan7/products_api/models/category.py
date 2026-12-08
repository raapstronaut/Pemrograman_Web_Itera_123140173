from sqlalchemy import Column, String, Text
from sqlalchemy.orm import relationship
from .base import BaseModel


class Category(BaseModel):
    """Model untuk kategori produk."""
    __tablename__ = 'categories'

    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)

    products = relationship(
        'Product',
        back_populates='category'
    )

    def __repr__(self):
        return f"<Category(name='{self.name}')>"