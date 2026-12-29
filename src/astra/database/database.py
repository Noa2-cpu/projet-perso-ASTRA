import sqlite3
from astra.models.planet import Planet

class Database:

    def __init__(self, path: str):
        self.path = path
        if not self.path:
            raise ValueError("la connexion est nulle.")


    def connect(self)->sqlite3.Connection:
        return sqlite3.connect(self.path)


    def create_tables(self):
        connection = self.connect()
        try:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS planets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                mass REAL NOT NULL,
                radius REAL NOT NULL,
                orbital_period REAL NOT NULL
                )
            """)
            connection.commit()
        finally:
            connection.close()


    def save_planet(self, planet: Planet) -> None:
        connection = self.connect()
        try:
            connection.execute("""
                INSERT INTO planets 
                (name, mass, radius, orbital_period)
                VALUES (?, ?, ?, ?)
            """, (planet.name, planet.mass, planet.radius, planet.orbital_period))
            connection.commit()
             
        except sqlite3.IntegrityError as e:
            raise ValueError("Une planète ayant ce nom existe déjà.") from e
        finally:
            connection.close()