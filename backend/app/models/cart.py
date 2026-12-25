from .base import Base
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, JSON, Integer, Numeric, Boolean, ForeignKey

class Cart(Base):
    __tablename__ = "carts"

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    restaurant_id: Mapped[str] = mapped_column(ForeignKey("restaurants.id"), nullable=False)
    total: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    discounted_total: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False)
    discount_id: Mapped[int] = mapped_column(ForeignKey("discounts.id"), nullable=True)


    cart_items: Mapped[list["CartItem"]] = relationship(back_populates="cart")
