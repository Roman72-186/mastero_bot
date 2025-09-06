from sqlalchemy import Column, Integer, String, ForeignKey, Text, Date, Time, DateTime
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class Enterprise(Base):
    __tablename__ = "enterprises"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)
    phone = Column(String(50), nullable=True)
    applications = relationship("Application", back_populates="enterprise")


class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True, index=True)
    enterprise_id = Column(Integer, ForeignKey("enterprises.id"))
    printer_model = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    visit_date = Column(Date, nullable=False)
    visit_time = Column(Time, nullable=False)
    status = Column(String(50), default="new")
    created_at = Column(DateTime, default=datetime.utcnow)

    telegram_id = Column(String(50), nullable=True)  # 🔹 связь с пользователем

    enterprise = relationship("Enterprise", back_populates="applications")
