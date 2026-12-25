from .base import Base
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text

# Promo
# id int pk
# promo_code varchar not null unique
# description varchar

class Promo(Base):
    __tablename__ = "promos"

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    promo_code: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)

    discounts: Mapped[list["Discount"]] = relationship(back_populates="promo")