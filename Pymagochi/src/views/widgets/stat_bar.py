"""
Barre de stat animée : la valeur affichée glisse (lerp) vers la valeur cible,
jamais de saut instantané même si la stat change brutalement.
"""

import pygame

from src.config import colors
from src.systems.animator import ValeurLissee
from src.utils import shapes


class BarreStat:
    """Barre arrondie avec icône/label, qui suit une valeur cible en douceur."""

    def __init__(self, position, taille, couleur_remplissage, label, valeur_initiale=100, valeur_max=100):
        self.position = position
        self.taille = taille  # (largeur, hauteur)
        self.couleur_remplissage = couleur_remplissage
        self.label = label
        self.valeur_max = valeur_max
        self.valeur_lissee = ValeurLissee(valeur_initiale, vitesse=4.0)
        self._police = pygame.font.SysFont("arial", 14, bold=True)

    def definir_valeur(self, valeur):
        """Met à jour la cible vers laquelle la barre doit s'animer."""
        self.valeur_lissee.definir_cible(max(0, min(self.valeur_max, valeur)))

    def mettre_a_jour(self, dt):
        self.valeur_lissee.mettre_a_jour(dt)

    def dessiner(self, surface):
        x, y = self.position
        largeur, hauteur = self.taille

        texte_label = self._police.render(self.label, True, colors.NOIR_DOUX)
        surface.blit(texte_label, (x, y - 16))

        fond_rect = pygame.Rect(x, y, largeur, hauteur)
        shapes.rect_arrondi(surface, fond_rect, colors.BARRE_FOND, rayon=hauteur // 2,
                             largeur_bord=2, couleur_bord=colors.BRUN_CONTOUR)

        ratio = self.valeur_lissee.valeur / self.valeur_max
        largeur_remplie = max(hauteur, int(largeur * ratio)) if ratio > 0 else 0
        if largeur_remplie > 0:
            remplissage_rect = pygame.Rect(x, y, largeur_remplie, hauteur)
            shapes.rect_arrondi(surface, remplissage_rect, self.couleur_remplissage, rayon=hauteur // 2)
