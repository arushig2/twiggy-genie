from .base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, JSON, Integer

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    name: Mapped[str] = mapped_column(String(100),nullable=False)
    phone_number: Mapped[str]  = mapped_column(String(10), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    address: Mapped[str] = mapped_column(String(255), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    preferences: Mapped[dict] = mapped_column(JSON, nullable=True)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
