from astra.models.planet import Planet
from astra.database.database import Database

class PlanetService:

    def __init__(self, database: Database):
        self.database = database

    def add_planet(self, planet: Planet)->None:
        self.database.save_planet(planet)
        
        

    def get_all(self) -> list[Planet]:
        return self.database.get_all_planets()


    def get_by_name(self, name: str) -> Planet | None:
        return self.database.get_planet_by_name(name)


    def get_count(self)->int:
        return self.database.get_planet_count()


    def remove_planet(self, name: str)->None:
        self.database.delete_planet(name)
        

    def update_planet(self, name: str, mass: float, radius: float, orbital_period: float)->Planet:
        return self.database.update_planet(name, mass, radius, orbital_period)


    def sort_by_mass(self)->list[Planet]:
        return sorted(self.get_all(), key = lambda m: m.mass)


    def sort_by_radius(self)->list[Planet]:
        return sorted(self.get_all(), key = lambda r: r.radius)


    def sort_by_orbital_period(self)->list[Planet]:
        return sorted(self.get_all(), key = lambda o: o.orbital_period)


    def get_largest_planet(self)->Planet | None:
        if self.get_count() == 0:
            return None
        
        sorted_planets = self.sort_by_radius()
        return sorted_planets[-1]


    def get_smallest_planet(self)->Planet | None:
        if self.get_count() == 0:
            return None

        return self.sort_by_radius()[0]


    def get_planets_by_mass_range(self, val1: float, val2: float)->list[Planet]:        
        if val1 > val2:
            raise ValueError("La masse minimale doit être inférieure ou égale à la masse maximale.")
        
        return [
            planet for planet in self.get_all() if val1 <= planet.mass <= val2
        ]


    def search_by_name(self, search: str)->list[Planet]:
        recherche = search.strip().lower()

        return [
            planet for planet in self.get_all() if recherche in planet.name.lower()
        ]

    def get_total_mass(self) -> float:
        return sum(planet.mass for planet in self.get_all())