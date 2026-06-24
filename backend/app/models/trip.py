from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.database.session import Base


class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    battery_percentage = Column(Float, nullable=False)

    vehicle = relationship("Vehicle")
    stops = relationship("TripStop", back_populates="trip", cascade="all, delete-orphan")
