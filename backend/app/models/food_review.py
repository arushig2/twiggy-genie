from .base import Base
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, Text, ForeignKey, PrimaryKeyConstraint


class FoodReview(Base):
    __tablename__ = "food_reviews"

    order_id: Mapped[int] = mapped_column(Integer, ForeignKey("orders.id"), nullable=False)
    food_id: Mapped[str] = mapped_column(ForeignKey("food_items.id"), nullable=False)
    review: Mapped[str] = mapped_column(Text, nullable=True)
    food_rating: Mapped[int] = mapped_column(Integer, nullable=False)

    __table_args__ = (
        PrimaryKeyConstraint('order_id', 'food_id'),
    )
    
    order: Mapped["Order"] = relationship(back_populates="food_reviews")


