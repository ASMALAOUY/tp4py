from abc import ABC, abstractmethod
import math

class Forme(ABC):
    @abstractmethod
    def aire(self):
        """Méthode à implémenter dans chaque sous-classe."""
        pass

    def __str__(self):
        """Affichage générique basé sur le polymorphisme."""
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"



class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur



class Carre(Rectangle):
    def __init__(self, cote):
       
        super().__init__(cote, cote)

    def __str__(self):
        return f"Carré – aire : {self.aire():.2f}"


class ColorMixin:
    def __init__(self, couleur="blanc"):
        self.couleur = couleur

    def afficher_couleur(self):
        return f"Couleur : {self.couleur}"


class CercleColoré(ColorMixin, Cercle):
    def __init__(self, rayon, couleur="blanc"):
        ColorMixin.__init__(self, couleur)
        Cercle.__init__(self, rayon)

    def __str__(self):
        return f"{self.__class__.__name__} ({self.couleur}) – aire : {self.aire():.2f}"


if __name__ == "__main__":
    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2),
        Carre(4),
        CercleColoré(2, "rouge")
    ]

    for f in formes:
        print(f)
