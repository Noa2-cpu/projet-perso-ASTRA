import pytest

from astra.models.planet import Planet
from astra.database.database import Database
from astra.services.planet_service import PlanetService

@pytest.fixture
def service(tmp_path):
    db = Database(str(tmp_path / "test.db"))
    db.create_tables()

    return PlanetService(db)

def test_add_planet(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)

    service.add_planet(earth)

    assert service.get_count() == 1
    assert service.get_by_name("Terre") is not None

def test_add_duplicate_planet(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)

    service.add_planet(earth)

    with pytest.raises(ValueError):
        service.add_planet(earth)

    assert service.get_count() == 1

def test_get_all(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)

    service.add_planet(earth)
    service.add_planet(mars)

    planets = service.get_all()

    assert len(planets) == 2

def test_get_by_name(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)

    service.add_planet(earth)

    planet = service.get_by_name("Terre")

    assert planet is not None
    assert planet.name == "Terre"

def test_get_nonexistent_planet(service):
    assert service.get_by_name("Pluton") is None

def test_get_by_name_case_insensitive(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)

    service.add_planet(earth)

    assert service.get_by_name("terre") is not None

def test_get_count(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)

    assert service.get_count() == 0

    service.add_planet(earth)
    assert service.get_count() == 1

    service.add_planet(mars)
    assert service.get_count() == 2

def test_planet_persistence(tmp_path):
    db_path = str(tmp_path / "test.db")

    db1 = Database(db_path)
    db1.create_tables()

    service1 = PlanetService(db1)

    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    service1.add_planet(earth)

    db2 = Database(db_path)
    service2 = PlanetService(db2)

    assert service2.get_count() == 1
    assert service2.get_by_name("Terre") is not None

def test_sort_by_mass(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)
    mercury = Planet("Mercure", 3.3011e23, 2439.7, 87.97)

    service.add_planet(earth)
    service.add_planet(mars)
    service.add_planet(mercury)

    result = service.sort_by_mass()

    assert result[0].name == "Mercure"
    assert result[1].name == "Mars"
    assert result[2].name == "Terre"

def test_sort_by_radius(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)
    mercury = Planet("Mercure", 3.3011e23, 2439.7, 87.97)

    service.add_planet(earth)
    service.add_planet(mars)
    service.add_planet(mercury)

    result = service.sort_by_radius()

    assert result[0].name == "Mercure"
    assert result[-1].name == "Terre"

def test_sort_by_orbital_period(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)
    mercury = Planet("Mercure", 3.3011e23, 2439.7, 87.97)

    service.add_planet(earth)
    service.add_planet(mars)
    service.add_planet(mercury)

    result = service.sort_by_orbital_period()

    assert result[0].name == "Mercure"
    assert result[1].name == "Terre"
    assert result[2].name == "Mars"

def test_get_largest_planet(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)

    service.add_planet(earth)
    service.add_planet(mars)

    result = service.get_largest_planet()

    assert result.name == "Terre"

def test_get_smallest_planet(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)

    service.add_planet(earth)
    service.add_planet(mars)

    result = service.get_smallest_planet()

    assert result.name == "Mars"

def test_largest_and_smallest_planet_empty(service):
    assert service.get_largest_planet() is None
    assert service.get_smallest_planet() is None

def test_get_planets_by_mass_range(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)
    mercury = Planet("Mercure", 3.3011e23, 2439.7, 87.97)

    service.add_planet(earth)
    service.add_planet(mars)
    service.add_planet(mercury)

    result = service.get_planets_by_mass_range(
        3e23,
        7e23
    )

    assert len(result) == 2
    assert {planet.name for planet in result} == {"Mars", "Mercure"}

def test_get_planets_by_mass_range_empty(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)

    service.add_planet(earth)

    result = service.get_planets_by_mass_range(1e20, 2e20)

    assert result == []

def test_get_planets_by_mass_range_invalid_values(service):
    with pytest.raises(ValueError):
        service.get_planets_by_mass_range(1e25, 1e20)

def test_search_by_name(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)
    mercury = Planet("Mercure", 3.3011e23, 2439.7, 87.97)

    service.add_planet(earth)
    service.add_planet(mars)
    service.add_planet(mercury)

    result = service.search_by_name("ar")

    assert len(result) == 1
    assert result[0].name == "Mars"

def test_search_by_name_case_insensitive(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)

    service.add_planet(earth)

    result = service.search_by_name("TER")

    assert len(result) == 1
    assert result[0].name == "Terre"

def test_search_by_name_not_found(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)

    service.add_planet(earth)

    assert service.search_by_name("Jupiter") == []

def test_get_total_mass(service):
    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)

    service.add_planet(earth)
    service.add_planet(mars)

    expected = earth.mass + mars.mass

    assert service.get_total_mass() == expected

def test_get_total_mass_empty(service):
    assert service.get_total_mass() == 0

def test_update_and_delete_persistence(tmp_path):
    db_path = str(tmp_path / "test.db")

    db1 = Database(db_path)
    db1.create_tables()

    service1 = PlanetService(db1)

    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    service1.add_planet(earth)

    service1.update_planet(
        "Terre",
        6e24,
        6400,
        366
    )

    db2 = Database(db_path)
    service2 = PlanetService(db2)

    updated = service2.get_by_name("Terre")

    assert updated.mass == 6e24
    assert updated.radius == 6400
    assert updated.orbital_period == 366

    service2.remove_planet("Terre")

    db3 = Database(db_path)
    service3 = PlanetService(db3)

    assert service3.get_by_name("Terre") is None
    assert service3.get_count() == 0

