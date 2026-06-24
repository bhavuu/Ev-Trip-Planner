from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import SessionLocal
from app.schemas.vehicle import VehicleOut
from app.services.vehicle_service import VehicleService

router = APIRouter(prefix="/vehicles", tags=["vehicles"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("", response_model=list[VehicleOut])
def list_vehicles(db: Session = Depends(get_db)) -> list[VehicleOut]:
    service = VehicleService(db)
    vehicles = service.list_vehicles()
    return [
        VehicleOut(
            id=vehicle.id,
            model=vehicle.model,
            battery_kwh=vehicle.battery_kwh,
            claimed_range_km=vehicle.claimed_range_km,
            real_world_range_km=vehicle.real_world_range_km,
            max_dc_charging_kw=vehicle.max_dc_charging_kw,
        )
        for vehicle in vehicles
    ]
