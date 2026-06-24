from sqlalchemy import Column, Integer, String, Float
from app.database.session import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    model = Column(String, nullable=False)
    battery_kwh = Column(Float, nullable=False)
    claimed_range_km = Column(Float, nullable=False)
    real_world_range_km = Column(Float, nullable=False)
    max_dc_charging_kw = Column(Float, nullable=False)
