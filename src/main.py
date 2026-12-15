from astra.models.planet import Planet
from astra.services.planet_service import PlanetService

def main():
    service = PlanetService()

    mercury = Planet(
        name="Mercure",
        mass=3.3011e23,
        radius=2439.7,
        orbital_period=87.97
    )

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
        orbital_period=686.98
    )

    service.add_planet(mercury)
    service.add_planet(earth)
    service.add_planet(mars)

    print("===== ASTRA SPACE DATABASE =====")
    
    for planet in service.get_all():
        print()
        print(planet.display())

    print()
    print(f"Nombre de planètes : {service.get_count()}")

if __name__ == "__main__":
    main()