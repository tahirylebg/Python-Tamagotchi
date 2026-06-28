"""
Bouton d'action avec vrais états idle/hover/pressed/disabled,
feedback visuel (scale-down au clic, ombre, couleur réactive).
"""

import pygame

from src.config import colors
from src.utils import shapes


class Bouton:
    """Bouton rectangulaire arrondi, cliquable, avec callback `au_clic`."""

    def __init__(self, rect, texte, au_clic=None, actif=True):
        self.rect = pygame.Rect(rect)
        self.texte = texte
        self.au_clic = au_clic
        self.actif = actif

        self._survole = False
        self._presse = False
        self._echelle_animee = 1.0  # scale-down visuel au clic
        self._police = pygame.font.SysFont("arial", 16, bold=True)

    def gerer_evenement(self, evenement):
        if not self.actif:
            return

        if evenement.type == pygame.MOUSEMOTION:
            self._survole = self.rect.collidepoint(evenement.pos)

        elif evenement.type == pygame.MOUSEBUTTONDOWN and evenement.button == 1:
            if self.rect.collidepoint(evenement.pos):
                self._presse = True

        elif evenement.type == pygame.MOUSEBUTTONUP and evenement.button == 1:
            if self._presse and self.rect.collidepoint(evenement.pos):
                if self.au_clic:
                    self.au_clic()
            self._presse = False

    def mettre_a_jour(self, dt):
        cible = 0.92 if self._presse else 1.0
        vitesse = 10.0
        t = min(1.0, dt * vitesse)
        self._echelle_animee += (cible - self._echelle_animee) * t

    def dessiner(self, surface):
        if not self.actif:
            couleur = colors.BOUTON_DISABLED
        elif self._presse:
            couleur = colors.BOUTON_PRESSED
        elif self._survole:
            couleur = colors.BOUTON_HOVER
        else:
            couleur = colors.BOUTON_IDLE

        rect_anime = self.rect.copy()
        nouvelle_largeur = int(self.rect.width * self._echelle_animee)
        nouvelle_hauteur = int(self.rect.height * self._echelle_animee)
        rect_anime.width = nouvelle_largeur
        rect_anime.height = nouvelle_hauteur
        rect_anime.center = self.rect.center

        if self.actif:
            shapes.ombre_douce(surface, rect_anime, decalage=(0, 4), rayon=rect_anime.height // 2)

        shapes.rect_arrondi(surface, rect_anime, couleur, rayon=rect_anime.height // 2,
                             largeur_bord=2, couleur_bord=colors.BRUN_CONTOUR)

        couleur_texte = colors.BOUTON_TEXTE if self.actif else colors.GRIS_DOUX
        texte_rendu = self._police.render(self.texte, True, couleur_texte)
        surface.blit(texte_rendu, texte_rendu.get_rect(center=rect_anime.center))
