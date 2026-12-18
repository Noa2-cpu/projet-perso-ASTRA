from astra.models.planet import Planet

class PlanetService:

    def __init__(self):
        self.planets = []

    def add_planet(self, planet: Planet)->None:
        if not self.get_by_name(planet.name):
            self.planets.append(planet)
        else:
            raise ValueError("La planète est déjà dans le catalogue")
        

    def get_all(self) -> list[Planet]:
        return self.planets


    def get_by_name(self, name: str) -> Planet | None:
        for planet in self.planets:
            if planet.name.lower() == name.lower():
                return planet

        return None


    def get_count(self)->int:
        return len(self.planets)


    def remove_planet(self, name: str)->None:
        planet = self.get_by_name(name)
        if planet is not None:
            self.planets.remove(planet)
        else:
            raise ValueError("La planete n'existe pas, on ne peut pas la supprimer.")
        

    def update_planet(self, name: str, mass: float, radius: float, orbital_period: float)->Planet:
        planet = self.get_by_name(name)
        if planet is None:
            raise ValueError("La planete n'existe pas.")
        
        temporary_planet = Planet(
            name=name,
            mass=mass,
            radius=radius,
            orbital_period=orbital_period
        )

        planet.mass = temporary_planet.mass
        planet.radius = temporary_planet.radius
        planet.orbital_period = temporary_planet.orbital_period

        return planet


    def sort_by_mass(self)->list[Planet]:
        return sorted(self.planets, key = lambda m: m.mass)


    def sort_by_radius(self)->list[Planet]:
        return sorted(self.planets, key = lambda r: r.radius)


    def sort_by_orbital_period(self)->list[Planet]:
        return sorted(self.planets, key = lambda o: o.orbital_period)


    def get_largest_planet(self)->Planet | None:
        if self.get_count() == 0:
            return None
        
        sorted_planets = self.sort_by_radius()
        return sorted_planets[-1]


    def get_smallest_planet(self)->Planet | None:
        if self.get_count() == 0:
            return None

        return self.sort_by_radius[0]


    def get_planet_by_mass_range(self, val1: float, val2: float)->list[Planet] | None:
        if self.get_count() == 0:
            return None
        
        if val1 > val2:
            raise ValueError("La masse minimale doit être inférieure ou égale à la masse maximale.")
        
        return [
            planet for planet in self.planets if val1 <= planet.mass <= val2
        ]


    def search_by_name(self, search: str)->list[Planet] | None:
        if self.get_count() == 0:
            return None

        recherche = search.strip().lower()

        if not recherche:
            return None

        return [
            planet for planet in self.planets if recherche in planet.name.lower()
        ]

    def get_total_mass(self) -> float:
        return sum(planet.mass for planet in self.planets)