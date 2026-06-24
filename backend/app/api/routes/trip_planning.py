from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import SessionLocal
from app.schemas.trip_plan import TripPlanRequest, TripPlanResponse, TripStopOut
from app.services.route_service import RouteService
from app.services.trip_planning_service import TripPlanningService
from app.services.vehicle_service import VehicleService

router = APIRouter(prefix="/trip-plan", tags=["trip-planning"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("", response_model=TripPlanResponse)
def plan_trip(payload: TripPlanRequest, db: Session = Depends(get_db)) -> TripPlanResponse:
    vehicle_service = VehicleService(db)
    vehicle = vehicle_service.get_vehicle(payload.vehicle_id)
    if vehicle is None:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    route_service = RouteService()
    distance_km = route_service.estimate_distance_km(payload.source, payload.destination)
    planner = TripPlanningService(route_service)
    stops, final_arrival_battery = planner.plan_trip(vehicle, payload.battery_percentage, distance_km)

    return TripPlanResponse(
        distance_km=distance_km,
        recommended_stops=[TripStopOut(**stop) for stop in stops],
        final_arrival_battery=final_arrival_battery,
    )
