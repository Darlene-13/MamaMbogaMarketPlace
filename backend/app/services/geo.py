"""
Hyperlocal discovery helpers.

Uses the haversine formula in plain Python/SQL so the starter works on
SQLite with zero extra setup. At real scale, swap this for PostGIS
(geography column + ST_DWithin) or a dedicated geo-index (e.g. Redis GEO)
for sub-millisecond nearby-vendor queries. The API shape below won't need
to change, only the implementation of `nearby_vendor_ids`.
"""
import math

EARTH_RADIUS_KM = 6371.0


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return EARTH_RADIUS_KM * c


def bounding_box(lat: float, lon: float, radius_km: float) -> tuple[float, float, float, float]:
    """Cheap pre-filter box to shrink the candidate set before the precise
    haversine calculation. This keeps SQLite queries fast without a spatial index."""
    lat_delta = radius_km / 111.0  # ~111km per degree latitude
    lon_delta = radius_km / (111.0 * max(math.cos(math.radians(lat)), 0.01))
    return lat - lat_delta, lat + lat_delta, lon - lon_delta, lon + lon_delta
