import pytest

from astra.models.planet import Planet
from astra.services.planet_service import PlanetService


def test_create_planet():
    earth = Planet(
        name="Terre",
        mass=5.9722e24,
        radius=6371,
        orbital_period=365.256
    )

    assert earth.name == "Terre"
    assert earth.mass > 0


def test_invalid_planet():
    with pytest.raises(ValueError):
        Planet(
            name="Planète invalide",
            mass=-100,
            radius=100,
            orbital_period=100
        )

def test_densite_terre():
    earth = Planet(
            name="Terre",
            mass=5.9722e24,
            radius=6371,
            orbital_period=365.256
        )

    assert earth.get_density() == pytest.approx(5513.44)

def test_remove_planet_normal():
    service = PlanetService()
    earth = Planet(
                name="Terre",
                mass=5.9722e24,
                radius=6371,
                orbital_period=365.256
            )

    earth2 = Planet(
                    name="coucou",
                    mass=5.9722e24,
                    radius=6371,
                    orbital_period=365.256
                )
    service.add_planet(earth)
    service.add_planet(earth2)
    service.remove_planet("coucou")

    assert service.get_count() == 1

def test_remove_planet_inexistante():
    service = PlanetService()
    earth = Planet(
                name="Terre",
                mass=5.9722e24,
                radius=6371,
                orbital_period=365.256
            )

    earth2 = Planet(
                    name="coucou",
                    mass=5.9722e24,
                    radius=6371,
                    orbital_period=365.256
                )
    service.add_planet(earth)
    service.add_planet(earth2)
    with pytest.raises(ValueError):
        service.remove_planet("mars")

def test_remove_planet_casse():
    service = PlanetService()
    earth = Planet(
                name="Terre",
                mass=5.9722e24,
                radius=6371,
                orbital_period=365.256
            )

    earth2 = Planet(
                    name="coucou",
                    mass=5.9722e24,
                    radius=6371,
                    orbital_period=365.256
                )
    service.add_planet(earth)
    service.add_planet(earth2)
    service.remove_planet("COUCOU")

    assert service.get_count() == 1
    

def test_planet_service():
    service = PlanetService()

    earth = Planet(
        name="Terre",
        mass=5.9722e24,
        radius=6371,
        orbital_period=365.256
    )

    service.add_planet(earth)

    assert service.get_count() == 1
    assert service.get_by_name("terre") == earth

def test_planet_sort_by_mass():
    service = PlanetService()

    earth = Planet(name="Terre", mass=5.9722e24, radius=6371, orbital_period=365.256)
    mercury = Planet(name="Mercure", mass=3.3011e23, radius=2439.7, orbital_period=87.97)
    mars = Planet(name="Mars", mass=6.4171e23, radius=3389.5, orbital_period=686.98)

    service.add_planet(earth)
    service.add_planet(mercury)
    service.add_planet(mars)

    liste_trie = service.sort_by_mass()
    assert [planet.name for planet in liste_trie] == ["Mercure", "Mars", "Terre"]
    assert [planet.name for planet in service.planets] == ["Terre", "Mercure", "Mars"]

def test_planet_sort_by_radius():
    service = PlanetService()

    earth = Planet(name="Terre", mass=5.9722e24, radius=6371, orbital_period=365.256)
    mercury = Planet(name="Mercure", mass=3.3011e23, radius=2439.7, orbital_period=87.97)
    mars = Planet(name="Mars", mass=6.4171e23, radius=3389.5, orbital_period=686.98)

    service.add_planet(earth)
    service.add_planet(mercury)
    service.add_planet(mars)

    liste_trie = service.sort_by_radius()
    assert [planet.name for planet in liste_trie] == ["Mercure", "Mars", "Terre"]
    assert [planet.name for planet in service.planets] == ["Terre", "Mercure", "Mars"]

def test_largest_planet():
    service = PlanetService()

    earth = Planet(name="Terre", mass=5.9722e24, radius=6371, orbital_period=365.256)
    mercury = Planet(name="Mercure", mass=3.3011e23, radius=2439.7, orbital_period=87.97)

    service.add_planet(earth)
    service.add_planet(mercury)

    largest = service.get_largest_planet()
    assert largest.name == "Terre"

def test_largest_planet_empty():
    service = PlanetService()

    largest = service.get_largest_planet()
    assert largest == None

def test_largest_planet_single():
    service = PlanetService()

    earth = Planet(name="Terre", mass=5.9722e24, radius=6371, orbital_period=365.256)

    service.add_planet(earth)

    largest = service.get_largest_planet()
    assert largest.name == "Terre"
