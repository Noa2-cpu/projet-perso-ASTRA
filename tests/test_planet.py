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