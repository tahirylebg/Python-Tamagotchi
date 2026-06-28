"""
Popup/notification avec animation d'entrée (bounce-in) et de sortie (fade-out).
"""

import pygame

from src.config import colors
from src.systems.animator import ease_out_back
from src.utils import shapes


class Popup:
    """Petite carte flottante affichant un titre, qui apparaît puis disparaît seule."""

    def __init__(self, position_centre, titre, sous_titre="", duree_affichage=2.0):
        self.position_centre = position_centre
        self.titre = titre
        self.sous_titre = sous_titre
        self.duree_affichage = duree_affichage

        self.temps = 0.0
        self.duree_entree = 0.35
        self.duree_sortie = 0.35
        self.terminee = False

        self._police_titre = pygame.font.SysFont("arial", 22, bold=True)
        self._police_sous_titre = pygame.font.SysFont("arial", 15)

    def mettre_a_jour(self, dt):
        self.temps += dt
        duree_totale = self.duree_entree + self.duree_affichage + self.duree_sortie
        if self.temps >= duree_totale:
            self.terminee = True

    def _echelle_et_alpha(self):
        if self.temps < self.duree_entree:
            t = self.temps / self.duree_entree
            return ease_out_back(t), 255
        debut_sortie = self.duree_entree + self.duree_affichage
        if self.temps < debut_sortie:
            return 1.0, 255
        t = min(1.0, (self.temps - debut_sortie) / self.duree_sortie)
        return 1.0, int(255 * (1 - t))

    def dessiner(self, surface):
        echelle, alpha = self._echelle_et_alpha()
        if alpha <= 0:
            return

        largeur, hauteur = int(280 * echelle), int(90 * echelle)
        if largeur <= 0 or hauteur <= 0:
            return

        carte = pygame.Surface((largeur, hauteur), pygame.SRCALPHA)
        rect_carte = carte.get_rect()
        shapes.rect_arrondi(carte, rect_carte, (*colors.BLANC_CREME, alpha), rayon=20)
        pygame.draw.rect(carte, (*colors.ROSE_VIF, alpha), rect_carte, width=3, border_radius=20)

        police_titre_surf = self._police_titre.render(self.titre, True, colors.NOIR_DOUX)
        police_titre_surf.set_alpha(alpha)
        carte.blit(police_titre_surf, police_titre_surf.get_rect(center=(largeur // 2, hauteur // 3)))

        if self.sous_titre:
            sous_titre_surf = self._police_sous_titre.render(self.sous_titre, True, colors.GRIS_DOUX)
            sous_titre_surf.set_alpha(alpha)
            carte.blit(sous_titre_surf, sous_titre_surf.get_rect(center=(largeur // 2, hauteur * 2 // 3)))

        rect_final = carte.get_rect(center=self.position_centre)
        surface.blit(carte, rect_final.topleft)
