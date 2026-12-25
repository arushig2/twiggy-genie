from .base import Base
from decimal import Decimal
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, Numeric, String, Boolean, DateTime, ForeignKey

class Discount(Base):
    __tablename__ = "discounts"

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    restaurant_id: Mapped[str] = mapped_column(ForeignKey("restaurants.id"), nullable=False)
    promo_id: Mapped[int] = mapped_column(ForeignKey("promos.id"), nullable=False)
    min_value: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    discount_percent: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    valid_till: Mapped[datetime] = mapped_column(DateTime, nullable=False)

    restaurant: Mapped["Restaurant"] = relationship(back_populates="discounts")
    promo: Mapped["Promo"] = relationship(back_populates="discounts")