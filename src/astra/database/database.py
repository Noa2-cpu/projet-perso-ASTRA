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
                name TEXT NOT NULL UNIQUE COLLATE NOCASE,
                mass REAL NOT NULL,
                radius REAL NOT NULL,
                orbital_period REAL NOT NULL
                );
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
                VALUES (?, ?, ?, ?);
            """, (planet.name, planet.mass, planet.radius, planet.orbital_period))
            connection.commit()
             
        except sqlite3.IntegrityError as e:
            raise ValueError("Une planète ayant ce nom existe déjà.") from e
        finally:
            connection.close()


    def get_all_planets(self) -> list[Planet]:
        connection = self.connect()
        cursor = connection.cursor()
        try:
            cursor.execute("""
                SELECT * 
                FROM planets;
            """)
            lignes = cursor.fetchall()
            planets = []
            for id, name, mass, radius, orbital_period in lignes:
                temp = Planet(name = name, 
                              mass = mass, 
                              radius = radius, 
                              orbital_period = orbital_period)
                planets.append(temp)
            return planets
            
        finally:
            cursor.close()
            connection.close()


    def get_planet_by_name(self, name: str) -> Planet | None:
        connection = self.connect()
        cursor = connection.cursor()
        try:
            cursor.execute("""
                SELECT * 
                FROM planets
                WHERE name LIKE ? COLLATE NOCASE;
            """, (name,))
            ligne = cursor.fetchone()
            if ligne is not None:
                temp = Planet(name = ligne[1], 
                              mass = ligne[2], 
                              radius = ligne[3], 
                              orbital_period = ligne[4])
                return temp
            else:
                return None

        finally:
            cursor.close()
            connection.close()


    def update_planet(self, name: str, mass: float, radius: float, orbital_period: float) -> Planet:
        temp = Planet(name = name, 
                      mass = mass, 
                      radius = radius,
                      orbital_period = orbital_period)
        
        connection = self.connect()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                UPDATE planets
                SET mass = ?, radius = ?, orbital_period = ?
                WHERE name = ? COLLATE NOCASE;
            """, (mass, radius, orbital_period, name))
            connection.commit()
            if cursor.rowcount == 0:
                raise ValueError("La planète n'existe pas.")

            return temp

        finally:
            cursor.close()
            connection.close()


    def delete_planet(self, name: str) -> None:
        connection = self.connect()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                DELETE FROM planets
                WHERE name = ? COLLATE NOCASE;
            """, (name,))
            connection.commit()

            if cursor.rowcount == 0:
                raise ValueError("La planète n'existe pas.")

        finally:
            cursor.close()
            connection.close()

    def get_planet_count(self)->int:
        connection = self.connect()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT COUNT(*)
                FROM planets
            """)
            nombre = cursor.fetchone()

            return nombre[0]

        finally:
            cursor.close()
            connection.close()