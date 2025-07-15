from sqlalchemy import Column, Integer, ForeignKey, Float, String, JSON, Index
from sqlalchemy.orm import relationship
from app.core.database import Base


class Individual(Base):
    __tablename__ = "individuals"

    id = Column(Integer, primary_key=True, index=True)
    sample_id = Column(Integer, ForeignKey("samples.id", ondelete="CASCADE"), nullable=False)
    species_id = Column(Integer, ForeignKey("species.id", ondelete="CASCADE"), nullable=False, index=True)

    age = Column(Integer)
    length = Column(Float)   # см
    weight = Column(Float)   # г
    maturity_stage = Column(String)  # стадия зрелости
    fecundity = Column(Integer)      # количество икры
    additional_data = Column(JSON)   # JSONB

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    sample = relationship("Sample", back_populates="individuals")
    species = relationship("Species", back_populates="individuals")

    # Индексы для частых фильтров
    __table_args__ = (
        Index("ix_individuals_species_id", "species_id"),
        Index("ix_individuals_maturity_stage", "maturity_stage"),
        Index("ix_individuals_length", "length"),
        Index("ix_individuals_weight", "weight"),
        Index("ix_individuals_fecundity", "fecundity"),
        # GIN индекс для JSONB (миграция создаст отдельно)
    )