import sys
from pathlib import Path

from fastapi import FastAPI

backend_root = Path(__file__).resolve().parents[1]
if str(backend_root) not in sys.path:
    sys.path.insert(0, str(backend_root))

from app.api.routes import trip_planning, vehicles
from app.database.session import Base, SessionLocal, engine
from app.models.vehicle import Vehicle

Base.metadata.create_all(bind=engine)


def seed_default_vehicle() -> None:
    db = SessionLocal()
    try:
        if db.query(Vehicle).count() == 0:
            db.add(
                Vehicle(
                    model="MG Windsor EV",
                    battery_kwh=38.0,
                    claimed_range_km=460.0,
                    real_world_range_km=360.0,
                    max_dc_charging_kw=100.0,
                )
            )
            db.commit()
    finally:
        db.close()


seed_default_vehicle()

app = FastAPI(title="EV Trip Planner", version="0.1.0")

app.include_router(vehicles.router)
app.include_router(trip_planning.router)

@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
