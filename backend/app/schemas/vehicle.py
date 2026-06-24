from pydantic import BaseModel


class VehicleOut(BaseModel):
    id: int
    model: str
    battery_kwh: float
    claimed_range_km: float
    real_world_range_km: float
    max_dc_charging_kw: float
