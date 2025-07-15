from sqlalchemy import Column, Integer, String, DateTime, Float, Date, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base


class Sample(Base):
    __tablename__ = "samples"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False, index=True)
    region = Column(String, nullable=False, index=True)
    latitude = Column(Float)
    longitude = Column(Float)
    water_temperature = Column(Float)
    collection_method = Column(String)
    additional_data = Column(JSON)  # JSONB

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    individuals = relationship("Individual", back_populates="sample")