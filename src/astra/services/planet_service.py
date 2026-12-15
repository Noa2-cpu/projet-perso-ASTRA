from astra.models.planet import Planet

class PlanetService:

    def __init__(self):
        self.planets = []

    def add_planet(self, planet: Planet)->None:
        self.planets.append(planet)

    def get_all(self) -> list[Planet]:
        return self.planets

    def get_by_name(self, name: str) -> Planet | None:
        for planet in self.planets:
            if planet.name.lower() == name.lower():
                return planet

        return None

    def get_count(self)->int:
        return len(self.planets)