from .base import Base
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, Numeric, String, ForeignKey, PrimaryKeyConstraint

class OrderItem(Base):
    __tablename__ = "order_items"

    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"), nullable=False)
    food_id: Mapped[str] = mapped_column(ForeignKey("food_items.id"), nullable=False)
    food_name: Mapped[str] = mapped_column(String(150), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    __table_args__ = (
        PrimaryKeyConstraint('order_id', 'food_id'),
    )

    order: Mapped["Order"] = relationship(back_populates="order_items")