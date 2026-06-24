from fastapi.testclient import TestClient
from app.main import app
from app.models.vehicle import Vehicle
from app.services.trip_planning_service import TripPlanningService

client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_trip_plan_endpoint() -> None:
    response = client.post(
        "/trip-plan",
        json={
            "source": "Delhi",
            "destination": "Jaipur",
            "vehicle_id": 1,
            "battery_percentage": 90,
        },
    )
    assert response.status_code == 200


def test_trip_planning_uses_station_service_results() -> None:
    vehicle = Vehicle(
        id=1,
        model="MG Windsor EV",
        battery_kwh=38.0,
        claimed_range_km=460.0,
        real_world_range_km=360.0,
        max_dc_charging_kw=100.0,
    )

    class FakeChargingStationService:
        def fetch_nearby_stations(self, latitude: float, longitude: float, max_results: int = 10):
            return [{"name": "Charge Hub", "latitude": latitude, "longitude": longitude, "power_kw": 50.0}]

    planner = TripPlanningService(route_service=None, charging_station_service=FakeChargingStationService())
    stops, _ = planner.plan_trip(vehicle, 90.0, 600.0)

    assert stops[0]["station_name"] == "Charge Hub"
