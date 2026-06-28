"""
Transition de fondu (fade) entre deux images de scènes, jamais de cut brutal.
"""

import pygame

from src.systems.animator import ease_in_out_quad


class FonduTransition:
    """Fait un crossfade entre une image de départ et une image d'arrivée."""

    def __init__(self, surface_depart, surface_arrivee, duree=0.4):
        self.surface_depart = surface_depart
        self.surface_arrivee = surface_arrivee
        self.duree = duree
        self.temps = 0.0

    @property
    def terminee(self):
        return self.temps >= self.duree

    def mettre_a_jour(self, dt):
        self.temps += dt

    def dessiner(self, surface):
        t = ease_in_out_quad(min(1.0, self.temps / self.duree))

        surface.blit(self.surface_depart, (0, 0))

        arrivee_alpha = self.surface_arrivee.copy()
        arrivee_alpha.set_alpha(int(255 * t))
        surface.blit(arrivee_alpha, (0, 0))
