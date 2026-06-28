"""
Rendu vectoriel kawaii du pet : corps, visage expressif, micro-animations idle.
Tout est dessiné en formes (pas de sprites) en attendant les vrais assets.
"""

import random

import pygame

from src.config import colors
from src.config.constants import Etape, Emotion
from src.systems.animator import oscillation, ease_out_back
from src.utils import shapes


# Couleurs de corps par étape d'évolution (le pet "grandit" visuellement)
COULEUR_CORPS_PAR_ETAPE = {
    Etape.BEBE: colors.ROSE_POUDRE,
    Etape.ADO: colors.LAVANDE,
    Etape.ADULTE: colors.VERT_MENTHE,
}

# Taille du corps (rayon_x, rayon_y) par étape
TAILLE_PAR_ETAPE = {
    Etape.BEBE: (70, 64),
    Etape.ADO: (88, 80),
    Etape.ADULTE: (104, 94),
}


class VuePet:
    """
    Gère l'état visuel et le dessin du pet : respiration, clignement,
    rebond de câlin, et expression du visage selon l'émotion courante.
    """

    def __init__(self, position):
        self.position = position  # (x, y) centre du pet à l'écran

        self.temps_ecoule = 0.0

        # --- Clignement des yeux (boucle aléatoire) ---
        self.prochain_clignement = random.uniform(2.0, 5.0)
        self.duree_clignement = 0.0
        self.clignement_en_cours = False

        # --- Rebond de câlin (déclenché ponctuellement) ---
        self.rebond_temps = 0.0
        self.rebond_duree = 0.45
        self.rebond_actif = False

    def declencher_rebond(self):
        """Lance une petite animation de rebond (ex: quand on caresse le pet)."""
        self.rebond_temps = 0.0
        self.rebond_actif = True

    def mettre_a_jour(self, dt):
        self.temps_ecoule += dt

        # Cycle de clignement des yeux
        if self.clignement_en_cours:
            self.duree_clignement += dt
            if self.duree_clignement >= 0.12:
                self.clignement_en_cours = False
                self.prochain_clignement = random.uniform(2.5, 5.5)
        else:
            self.prochain_clignement -= dt
            if self.prochain_clignement <= 0:
                self.clignement_en_cours = True
                self.duree_clignement = 0.0

        # Rebond de câlin
        if self.rebond_actif:
            self.rebond_temps += dt
            if self.rebond_temps >= self.rebond_duree:
                self.rebond_actif = False

    def dessiner(self, surface, etape, emotion):
        rayon_x, rayon_y = TAILLE_PAR_ETAPE[etape]
        couleur_corps = COULEUR_CORPS_PAR_ETAPE[etape]

        # Respiration douce : légère oscillation verticale de la taille
        respiration = oscillation(self.temps_ecoule, periode=2.6, amplitude=3.0)

        # Rebond de câlin (décalage vertical avec easing rebondissant)
        decalage_y = 0.0
        if self.rebond_actif:
            t = min(1.0, self.rebond_temps / self.rebond_duree)
            decalage_y = -ease_out_back(t) * 14 if t < 0.5 else -(1 - ease_out_back((t - 0.5) * 2)) * 14

        centre = (self.position[0], self.position[1] + decalage_y)
        rayon_y_anime = rayon_y + respiration

        # --- Ombre au sol ---
        ombre_rect = pygame.Rect(0, 0, rayon_x * 1.6, 20)
        ombre_rect.center = (self.position[0], self.position[1] + rayon_y + 18)
        ombre_surf = pygame.Surface(ombre_rect.size, pygame.SRCALPHA)
        pygame.draw.ellipse(ombre_surf, (60, 50, 65, 50), ombre_surf.get_rect())
        surface.blit(ombre_surf, ombre_rect.topleft)

        # --- Corps ---
        shapes.blob(surface, centre, rayon_x, rayon_y_anime, couleur_corps)
        contour_rect = pygame.Rect(0, 0, rayon_x * 2, rayon_y_anime * 2)
        contour_rect.center = centre
        pygame.draw.ellipse(surface, colors.BRUN_CONTOUR, contour_rect, width=3)

        # --- Joues roses (blush) ---
        decalage_joue_x = rayon_x * 0.55
        shapes.blob(surface, (centre[0] - decalage_joue_x, centre[1] + rayon_y_anime * 0.15), 12, 8, colors.ROSE_VIF)
        shapes.blob(surface, (centre[0] + decalage_joue_x, centre[1] + rayon_y_anime * 0.15), 12, 8, colors.ROSE_VIF)

        self._dessiner_visage(surface, centre, rayon_y_anime, emotion)

        # --- ZZZ si endormi ---
        if emotion == Emotion.ENDORMI:
            self._dessiner_zzz(surface, centre, rayon_x)

    def _dessiner_visage(self, surface, centre, rayon_y, emotion):
        ecart_yeux = 26
        hauteur_yeux = centre[1] - rayon_y * 0.15

        ferme = self.clignement_en_cours or emotion == Emotion.ENDORMI

        for cote in (-1, 1):
            x_oeil = centre[0] + cote * ecart_yeux
            if ferme:
                pygame.draw.line(
                    surface, colors.BRUN_CONTOUR,
                    (x_oeil - 8, hauteur_yeux), (x_oeil + 8, hauteur_yeux), 3
                )
            else:
                pygame.draw.circle(surface, colors.BRUN_CONTOUR, (int(x_oeil), int(hauteur_yeux)), 7)
                # petit reflet blanc pour le côté "kawaii"
                pygame.draw.circle(surface, colors.BLANC_CREME, (int(x_oeil - 2), int(hauteur_yeux - 2)), 2)

        bouche_y = centre[1] + rayon_y * 0.25
        self._dessiner_bouche(surface, (centre[0], bouche_y), emotion)

    def _dessiner_bouche(self, surface, position, emotion):
        x, y = position

        if emotion == Emotion.CONTENT or emotion == Emotion.JOUE:
            rect = pygame.Rect(0, 0, 24, 14)
            rect.center = (x, y - 4)
            pygame.draw.arc(surface, colors.BRUN_CONTOUR, rect, 3.4, 6.0, 3)
        elif emotion == Emotion.TRISTE:
            rect = pygame.Rect(0, 0, 20, 12)
            rect.center = (x, y + 4)
            pygame.draw.arc(surface, colors.BRUN_CONTOUR, rect, 0.4, 2.9, 3)
        elif emotion == Emotion.FAIM:
            pygame.draw.circle(surface, colors.BRUN_CONTOUR, (int(x), int(y)), 6, 2)
        elif emotion == Emotion.SALE:
            pygame.draw.line(surface, colors.BRUN_CONTOUR, (x - 8, y), (x + 8, y), 3)
        elif emotion == Emotion.ENDORMI:
            pygame.draw.circle(surface, colors.BRUN_CONTOUR, (int(x), int(y)), 4, 2)

    def _dessiner_zzz(self, surface, centre, rayon_x):
        police = pygame.font.SysFont("comicsansms", 18, bold=True)
        flottement = oscillation(self.temps_ecoule, periode=1.8, amplitude=4.0)
        texte = police.render("Z z z", True, colors.VIOLET_VIF)
        position = (centre[0] + rayon_x * 0.6, centre[1] - rayon_x * 0.9 + flottement)
        surface.blit(texte, position)
