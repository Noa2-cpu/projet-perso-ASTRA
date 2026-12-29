import pytest
from astra.database.database import Database
from astra.models.planet import Planet


def test_save_planet(tmp_path):
    # Création d'une base temporaire
    db_path = tmp_path / "test_astra.db"
    database = Database(str(db_path))

    # Création de la table
    database.create_tables()

    # Création d'une planète
    earth = Planet(
        name="Terre",
        mass=5.9722e24,
        radius=6371,
        orbital_period=365.256
    )

    # Enregistrement
    database.save_planet(earth)

    # Vérification dans la base de données
    connection = database.connect()
    try:
        result = connection.execute(
            "SELECT name, mass, radius, orbital_period FROM planets WHERE name = ?",
            ("Terre",)
        ).fetchone()
    finally:
        connection.close()

    assert result is not None
    assert result[0] == "Terre"
    assert result[1] == earth.mass
    assert result[2] == earth.radius
    assert result[3] == earth.orbital_period


def test_save_duplicate_planet(tmp_path):
    db_path = tmp_path / "test_astra.db"
    database = Database(str(db_path))

    database.create_tables()

    earth = Planet(
        name="Terre",
        mass=5.9722e24,
        radius=6371,
        orbital_period=365.256
    )

    database.save_planet(earth)

    # Un deuxième enregistrement du même nom doit échouer
    with pytest.raises(ValueError):
        database.save_planet(earth)