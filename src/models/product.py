from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Float, func, UniqueConstraint
from sqlalchemy.orm import relationship
from src.core.database import Base

class Product(Base):
    __tablename__ = "product"

    product_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    seo_keyword = Column(String(255), nullable=True)
    meta_title = Column(String(255), nullable=True)
    meta_description = Column(Text, nullable=True)
    meta_keyword = Column(String(255), nullable=True)
    image = Column(String(255), nullable=True)
    status = Column(Integer, default=0) 
    date_added = Column(DateTime, server_default=func.now())
    date_modify = Column(DateTime, server_default=func.now(), onupdate=func.now())
    price = Column(Float, default=0.0)
    model = Column(String(255), nullable=True)
    manufacturer_id = Column(Integer, nullable=True)
    rating = Column(Float, default=0.0)
    viewed = Column(Integer, default=0)

    # Зв'язки
    images = relationship("ProductImage", back_populates="product", cascade="all, delete-orphan")
    attributes = relationship("ProductAttribute", back_populates="product", cascade="all, delete-orphan")
    categories = relationship("ProductCategory", back_populates="product", cascade="all, delete-orphan")


class ProductCategory(Base):
    __tablename__ = "product_category"

    product_category_id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("product.product_id", ondelete="CASCADE"), nullable=False)
    category_id = Column(Integer, ForeignKey("category.category_id", ondelete="CASCADE"), nullable=False)

    __table_args__ = (UniqueConstraint('product_id', 'category_id', name='_product_category_uc'),)

    product = relationship("Product", back_populates="categories")
    category = relationship("Category")


class ProductImage(Base):
    __tablename__ = "product_image"

    product_image_id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("product.product_id", ondelete="CASCADE"), nullable=False)
    image = Column(String(255), nullable=False)
    sort_order = Column(Integer, default=0)

    product = relationship("Product", back_populates="images")


class ProductAttribute(Base):
    __tablename__ = "product_attribute"

    product_attribute_id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("product.product_id", ondelete="CASCADE"), nullable=False)
    group_name = Column(String(255), nullable=True)
    name = Column(String(255), nullable=False)
    value = Column(String(255), nullable=False)
    sort_order = Column(Integer, default=0)

    product = relationship("Product", back_populates="attributes")