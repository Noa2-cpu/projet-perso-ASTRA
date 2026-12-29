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


def test_get_all_planets_empty(tmp_path):
    db_path = tmp_path / "test_astra.db"
    database = Database(str(db_path))
    database.create_tables()

    result = database.get_all_planets()

    assert result == []


def test_get_all_planets_one_planet(tmp_path):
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

    result = database.get_all_planets()

    assert len(result) == 1
    assert result[0].name == "Terre"
    assert result[0].mass == earth.mass
    assert result[0].radius == earth.radius
    assert result[0].orbital_period == earth.orbital_period


def test_get_all_planets_multiple_planets(tmp_path):
    db_path = tmp_path / "test_astra.db"
    database = Database(str(db_path))
    database.create_tables()

    earth = Planet(
        name="Terre",
        mass=5.9722e24,
        radius=6371,
        orbital_period=365.256
    )

    mars = Planet(
        name="Mars",
        mass=6.4171e23,
        radius=3389.5,
        orbital_period=687
    )

    mercury = Planet(
        name="Mercure",
        mass=3.3011e23,
        radius=2439.7,
        orbital_period=87.97
    )

    database.save_planet(earth)
    database.save_planet(mars)
    database.save_planet(mercury)

    result = database.get_all_planets()

    assert len(result) == 3

    names = [planet.name for planet in result]

    assert "Terre" in names
    assert "Mars" in names
    assert "Mercure" in names


def test_get_planet_by_name_existing(tmp_path):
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

    result = database.get_planet_by_name("Terre")

    assert result is not None
    assert result.name == "Terre"
    assert result.mass == earth.mass
    assert result.radius == earth.radius
    assert result.orbital_period == earth.orbital_period


def test_get_planet_by_name_not_existing(tmp_path):
    db_path = tmp_path / "test_astra.db"
    database = Database(str(db_path))
    database.create_tables()

    result = database.get_planet_by_name("Pluton")

    assert result is None


def test_get_planet_by_name_case_insensitive(tmp_path):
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

    result = database.get_planet_by_name("terre")

    assert result is not None
    assert result.name == "Terre"


def test_get_planet_by_name_empty_database(tmp_path):
    db_path = tmp_path / "test_astra.db"
    database = Database(str(db_path))
    database.create_tables()

    result = database.get_planet_by_name("Terre")

    assert result is None

def test_update_planet(tmp_path):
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

    result = database.update_planet(
        name="Terre",
        mass=6.0e24,
        radius=6400,
        orbital_period=366
    )

    assert result.name == "Terre"
    assert result.mass == 6.0e24
    assert result.radius == 6400
    assert result.orbital_period == 366

    # Vérification des données réellement enregistrées
    updated = database.get_planet_by_name("Terre")

    assert updated.mass == 6.0e24
    assert updated.radius == 6400
    assert updated.orbital_period == 366

def test_update_planet_not_existing(tmp_path):
    db_path = tmp_path / "test_astra.db"
    database = Database(str(db_path))
    database.create_tables()

    with pytest.raises(ValueError):
        database.update_planet(
            name="Pluton",
            mass=1.0,
            radius=1000,
            orbital_period=200
        )
def test_update_planet_negative_mass(tmp_path):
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

    with pytest.raises(ValueError):
        database.update_planet(
            name="Terre",
            mass=-100,
            radius=6400,
            orbital_period=366
        )
def test_update_planet_negative_radius(tmp_path):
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

    with pytest.raises(ValueError):
        database.update_planet(
            name="Terre",
            mass=6.0e24,
            radius=-100,
            orbital_period=366
        )

def test_update_planet_negative_orbital_period(tmp_path):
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

    with pytest.raises(ValueError):
        database.update_planet(
            name="Terre",
            mass=6.0e24,
            radius=6400,
            orbital_period=-10
        )

def test_update_planet_case_insensitive(tmp_path):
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

    database.update_planet(
        name="terre",
        mass=6.0e24,
        radius=6400,
        orbital_period=366
    )

    result = database.get_planet_by_name("Terre")

    assert result is not None
    assert result.mass == 6.0e24
    assert result.radius == 6400
    assert result.orbital_period == 366

def test_delete_planet(tmp_path):
    db = Database(str(tmp_path / "test.db"))
    db.create_tables()

    earth = Planet(
        name="Terre",
        mass=5.9722e24,
        radius=6371,
        orbital_period=365.256
    )

    db.save_planet(earth)

    db.delete_planet("Terre")

    assert db.get_planet_by_name("Terre") is None

def test_delete_nonexistent_planet(tmp_path):
    db = Database(str(tmp_path / "test.db"))
    db.create_tables()

    with pytest.raises(ValueError):
        db.delete_planet("Mars")

def test_delete_planet_case_insensitive(tmp_path):
    db = Database(str(tmp_path / "test.db"))
    db.create_tables()

    earth = Planet(
        name="Terre",
        mass=5.9722e24,
        radius=6371,
        orbital_period=365.256
    )

    db.save_planet(earth)

    db.delete_planet("terre")

    assert db.get_planet_by_name("Terre") is None

def test_delete_one_planet_among_many(tmp_path):
    db = Database(str(tmp_path / "test.db"))
    db.create_tables()

    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)

    db.save_planet(earth)
    db.save_planet(mars)

    db.delete_planet("Terre")

    assert db.get_planet_by_name("Terre") is None
    assert db.get_planet_by_name("Mars") is not None

def test_get_planet_count_empty(tmp_path):
    db = Database(str(tmp_path / "test.db"))
    db.create_tables()

    assert db.get_planet_count() == 0


def test_get_planet_count_one_planet(tmp_path):
    db = Database(str(tmp_path / "test.db"))
    db.create_tables()

    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    db.save_planet(earth)

    assert db.get_planet_count() == 1


def test_get_planet_count_multiple_planets(tmp_path):
    db = Database(str(tmp_path / "test.db"))
    db.create_tables()

    earth = Planet("Terre", 5.9722e24, 6371, 365.256)
    mars = Planet("Mars", 6.4171e23, 3389.5, 687)
    mercury = Planet("Mercure", 3.3011e23, 2439.7, 87.97)

    db.save_planet(earth)
    db.save_planet(mars)
    db.save_planet(mercury)

    assert db.get_planet_count() == 3