from app.services.route_service import RouteService


def test_route_service_returns_fallback_when_api_is_unavailable(monkeypatch):
    class FakeResponse:
        def __init__(self, payload, status_code=200):
            self._payload = payload
            self.status_code = status_code

        def json(self):
            return self._payload

    class FakeClient:
        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def get(self, *args, **kwargs):
            return FakeResponse({"features": []}, status_code=500)

    monkeypatch.setattr("app.services.route_service.httpx.Client", FakeClient)
    service = RouteService(api_key="dummy")

    result = service.get_route_info("Delhi", "Jaipur")

    assert result["distance_km"] > 0
    assert result["source"] == "Delhi"
    assert result["destination"] == "Jaipur"
