from dataclasses import dataclass

@dataclass
class Planet:
    name: str
    mass: float
    radius:float
    orbital_period: float

    def __post_init__(self):
        if self.mass <= 0:
            raise ValueError("La masse d'une planète doit être positive.")

        if self.radius <= 0:
            raise ValueError("Le rayon d'une planète doit être positif.")

        if self.orbital_period <= 0:
            raise ValueError("La période orbitale doit être supétieure à 0.")

        if len(self.name.strip()) == 0:
            raise ValueError("Le nom de la planète ne peut pas être vide.")

    def get_density(self)->float:
        import math

        volume = (4 / 3) * math.pi * ((self.radius * 1000) ** 3)
        return self.mass / volume

    def display(self) -> str:
        return (
            f"Planète : {self.name}\n"
            f"Masse : {self.mass:.3e} kg\n"
            f"Rayon : {self.radius:,.0f} km\n"
            f"Période orbitale : {self.orbital_period} jours\n"
            f"Densité : {self.get_density():.2f} kg/m³"
        )
