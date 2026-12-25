from .base import Base
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, Numeric, ForeignKey, PrimaryKeyConstraint

class CartItem(Base):
    __tablename__ = "cart_items"

    cart_id: Mapped[int] = mapped_column(ForeignKey("carts.id"), nullable=False)
    food_id: Mapped[str] = mapped_column(ForeignKey("food_items.id"), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    __table_args__ = (PrimaryKeyConstraint('cart_id', 'food_id'),)

    cart: Mapped["Cart"] = relationship(back_populates="cart_items")
   