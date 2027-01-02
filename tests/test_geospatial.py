import pytest

from app.services.geospatial import (
    InvalidCoordinateError,
    distance_to_geofence_km,
    extract_locations,
    haversine_km,
    inside_radius,
    normalize_country,
    normalize_location,
    normalize_region,
    validate_coordinates,
    within_geofence,
)


def test_location_extraction_preserves_explicitness_and_source():
    found = extract_locations("Report from Baghdad, Iraq at 33.3152,44.3661", source="report")
    assert any(item.latitude == 33.3152 and item.longitude == 44.3661 and item.confidence == 1.0 for item in found)
    assert any(item.country_code == "IQ" and item.latitude is None for item in found)
    assert all(item.source == "report" for item in found)


def test_geospatial_validation_distance_and_radius():
    distance = haversine_km((48.8566, 2.3522), (51.5074, -0.1278))
    assert 340 < distance < 350
    assert inside_radius((0, 0), (0, 0.1), 12)
    assert not inside_radius((0, 0), (0, 1), 12)
    with pytest.raises(ValueError): normalize_location({"name": "unknown", "latitude": 100, "longitude": 0})


def test_country_and_region_normalization_is_explicit():
    country = normalize_country("United States", source="publisher", confidence=0.7)
    assert country["iso2"] == "US"
    assert country["iso3"] == "USA"
    assert country["source"] == "publisher"
    assert normalize_country("ZZ") is None
    assert normalize_country("GBR")["iso2"] == "GB"
    assert normalize_region("California")["code"] == "US-CA"
    assert normalize_region("US-CA", country_code="FR") is None


def test_coordinate_validation_and_dms_parsing_are_conservative():
    assert validate_coordinates("48.8566", "2.3522") == (48.8566, 2.3522)
    for pair in ((91, 0), (0, 181), (float("inf"), 0)):
        with pytest.raises(InvalidCoordinateError):
            validate_coordinates(*pair)

    found = extract_locations("Backup: 51°30'26\"N, 0°07'39\"W")
    assert len(found) == 1
    assert found[0].latitude == pytest.approx(51.5072, abs=0.001)
    assert found[0].longitude == pytest.approx(-0.1275, abs=0.001)
    assert found[0].confidence == 0.99


def test_named_place_never_receives_invented_coordinates():
    found = extract_locations("The convoy is near Baghdad, Iraq and California.", source="field-report", locator="paragraph-4")
    assert any(item.country_code == "IQ" for item in found)
    assert any(item.region_code == "US-CA" for item in found)
    assert all(item.latitude is None and item.longitude is None for item in found)
    assert all(item.source == "field-report" for item in found)


def test_geofence_helpers_cover_circle_and_polygon():
    circle = {"center": (48.8566, 2.3522), "radius_km": 5}
    assert within_geofence((48.8566, 2.3522), circle)
    assert not within_geofence((49.5, 2.3522), circle)
    assert distance_to_geofence_km((48.8566, 2.3522), circle) == 0
    assert distance_to_geofence_km((49.0, 2.3522), circle) > 0

    polygon = [(0, 0), (0, 2), (2, 2), (2, 0)]
    assert within_geofence((1, 1), polygon)
    assert not within_geofence((3, 1), polygon)
    assert distance_to_geofence_km((1, 1), polygon) > 0
