from sqlalchemy import Column, Integer, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.database.session import Base


class TripStop(Base):
    __tablename__ = "trip_stops"

    id = Column(Integer, primary_key=True, index=True)
    trip_id = Column(Integer, ForeignKey("trips.id"), nullable=False)
    station_id = Column(Integer, ForeignKey("charging_stations.id"), nullable=False)
    arrival_battery = Column(Float, nullable=False)
    charge_to_percentage = Column(Float, nullable=False)
    estimated_charging_minutes = Column(Float, nullable=False)

    trip = relationship("Trip", back_populates="stops")
    station = relationship("ChargingStation")
