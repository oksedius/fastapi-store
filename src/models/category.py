from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from src.core.database import Base

class Category(Base):
    __tablename__ = "category"

    category_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    parent_category_id = Column(Integer, ForeignKey("category.category_id"), nullable=True, default=None)
    seo_keyword = Column(String(255), nullable=True)
    meta_title = Column(String(255), nullable=True)
    meta_description = Column(Text, nullable=True)
    meta_keyword = Column(String(255), nullable=True)
    image = Column(String(255), nullable=True)
    status = Column(Integer, default=1)  
    date_added = Column(DateTime, server_default=func.now())
    date_modify = Column(DateTime, server_default=func.now(), onupdate=func.now())

    subcategories = relationship("Category", backref="parent", remote_side=[category_id])