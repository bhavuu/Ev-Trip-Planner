from sqlalchemy.orm import Session
from app.models.vehicle import Vehicle


class VehicleService:
    def __init__(self, db: Session):
        self.db = db

    def list_vehicles(self) -> list[Vehicle]:
        return self.db.query(Vehicle).all()

    def get_vehicle(self, vehicle_id: int) -> Vehicle | None:
        return self.db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
