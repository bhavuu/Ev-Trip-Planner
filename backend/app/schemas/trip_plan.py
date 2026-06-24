from pydantic import BaseModel, Field


class TripPlanRequest(BaseModel):
    source: str = Field(..., min_length=1)
    destination: str = Field(..., min_length=1)
    vehicle_id: int
    battery_percentage: float = Field(..., ge=0, le=100)


class TripStopOut(BaseModel):
    station_name: str
    arrival_battery: float
    estimated_charging_minutes: float
    charge_to_percentage: float


class TripPlanResponse(BaseModel):
    distance_km: float
    recommended_stops: list[TripStopOut]
    final_arrival_battery: float
