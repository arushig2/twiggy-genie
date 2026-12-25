from .base import Base
from decimal import Decimal
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, Numeric,String, ForeignKey, DateTime, Text

class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    restaurant_id: Mapped[str] = mapped_column(ForeignKey("restaurants.id"), nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    completed_in_minutes: Mapped[int] = mapped_column(Integer, nullable=True)
    payment_status: Mapped[str] = mapped_column(String(50), default="PENDING", nullable=False)
    special_request: Mapped[str] = mapped_column(Text, nullable=True)
    total: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    discounted_total: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=True)
    discount_id: Mapped[int] = mapped_column(ForeignKey("discounts.id"), nullable=True)
    delivery_address: Mapped[str] = mapped_column(String(500), nullable=False)
    latitude: Mapped[Decimal] = mapped_column(Numeric(10, 6), nullable=True)
    longitude: Mapped[Decimal] = mapped_column(Numeric(10, 6), nullable=True)
    eta: Mapped[int] = mapped_column(Integer, nullable=True)
    rider_id: Mapped[int] = mapped_column(ForeignKey("riders.id"), nullable=True)
    delivered_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=True)

    order_items: Mapped[list["OrderItem"]] = relationship(back_populates="order")
    rider: Mapped["Rider | None"] = relationship(back_populates="orders")
    food_reviews: Mapped[list["FoodReview"]] = relationship(back_populates="order")
    rider_review: Mapped["RiderReview | None"] = relationship(back_populates="order")