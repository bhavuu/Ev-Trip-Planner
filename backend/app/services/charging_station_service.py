import httpx
from sqlalchemy.orm import Session
from app.configuration.settings import settings
from app.models.charging_station import ChargingStation


class ChargingStationService:
    def __init__(self, db: Session, api_key: str | None = None):
        self.db = db
        self.api_key = api_key or settings.openchargemap_api_key

    def list_stations(self) -> list[ChargingStation]:
        return self.db.query(ChargingStation).all()

    def fetch_nearby_stations(self, latitude: float, longitude: float, max_results: int = 10) -> list[dict]:
        if not self.api_key:
            return []

        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.get(
                    "https://api.openchargemap.io/v3/poi/",
                    params={
                        "output": "json",
                        "latitude": latitude,
                        "longitude": longitude,
                        "maxresults": max_results,
                    },
                    headers={"X-API-Key": self.api_key},
                )
                if response.status_code != 200:
                    raise RuntimeError(f"OCM request failed: {response.status_code}")
                data = response.json()
                return [
                    {
                        "name": item.get("AddressInfo", {}).get("Title", "Charging Station"),
                        "latitude": item.get("AddressInfo", {}).get("Latitude"),
                        "longitude": item.get("AddressInfo", {}).get("Longitude"),
                        "power_kw": item.get("Connections", [{}])[0].get("PowerKW"),
                    }
                    for item in data[:max_results]
                ]
        except Exception:
            return []
