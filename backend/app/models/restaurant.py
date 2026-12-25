from .base import Base
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, JSON, Integer, Numeric, Boolean

class Restaurant(Base):
    __tablename__ = "restaurants"

    id: Mapped[str] = mapped_column(String(4), primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str]  = mapped_column(String(400), nullable=True)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    cuisine: Mapped[str] = mapped_column(String(200), nullable=False)
    latitude: Mapped[Decimal] = mapped_column(Numeric(9,6), nullable=False)
    longitude: Mapped[Decimal] = mapped_column(Numeric(9,6), nullable=False)
    rating: Mapped[Decimal] = mapped_column(Numeric(3,2), nullable=True)
    open_hours: Mapped[dict] = mapped_column(JSON, nullable=True)
    price_band: Mapped[int] = mapped_column(Integer, nullable=True)
    is_open: Mapped[bool] = mapped_column(Boolean, nullable=True)

    food_items: Mapped[list["FoodItem"]] = relationship(back_populates="restaurant")
    discounts: Mapped[list["Discount"]] = relationship(back_populates="restaurant")