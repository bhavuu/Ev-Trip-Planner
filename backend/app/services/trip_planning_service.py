from app.models.vehicle import Vehicle


class TripPlanningService:
    def __init__(self, route_service, charging_station_service=None):
        self.route_service = route_service
        self.charging_station_service = charging_station_service

    def plan_trip(self, vehicle: Vehicle, battery_percentage: float, distance_km: float) -> tuple[list[dict], float]:
        effective_range = vehicle.real_world_range_km * (battery_percentage / 100.0)
        stops: list[dict] = []
        remaining_distance = distance_km
        current_battery = battery_percentage

        while remaining_distance > effective_range:
            station_info = self._select_station()
            station_name = station_info.get("name", "Fast Charger") if station_info else "Fast Charger"
            station_power_kw = station_info.get("power_kw", vehicle.max_dc_charging_kw) if station_info else vehicle.max_dc_charging_kw

            arrival_battery = max(0.0, current_battery - (remaining_distance / max(1.0, effective_range)) * 100.0)
            charge_to_percentage = min(100.0, max(current_battery, 80.0))
            charging_minutes = max(10.0, (charge_to_percentage - current_battery) * 2.0 + (0.05 * (vehicle.max_dc_charging_kw - station_power_kw)))

            stops.append(
                {
                    "station_name": station_name,
                    "arrival_battery": round(arrival_battery, 1),
                    "estimated_charging_minutes": round(charging_minutes, 1),
                    "charge_to_percentage": round(charge_to_percentage, 1),
                }
            )

            current_battery = charge_to_percentage
            remaining_distance = max(0.0, remaining_distance - effective_range)
            effective_range = vehicle.real_world_range_km * (current_battery / 100.0)

        final_arrival_battery = max(0.0, current_battery - (remaining_distance / max(1.0, effective_range)) * 100.0)
        return stops, round(final_arrival_battery, 1)

    def _select_station(self) -> dict | None:
        if not self.charging_station_service:
            return None
        stations = self.charging_station_service.fetch_nearby_stations(28.6, 77.2, max_results=3)
        return stations[0] if stations else None
