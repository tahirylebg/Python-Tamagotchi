"""
Mini-jeu : attraper des bonbons qui tombent avec un panier déplacé à la souris.
Chaque bonbon attrapé augmente l'humeur du pet. Le score restant nourrit le bonheur.
"""

import random

import pygame

from src.systems.state_machine import Scene
from src.config import colors, constants
from src.utils import shapes


COULEURS_BONBONS = [colors.ROSE_VIF, colors.JAUNE_VIF, colors.VERT_VIF, colors.VIOLET_VIF]
DUREE_PARTIE = 20.0


class Bonbon:
    def __init__(self):
        self.x = random.uniform(40, constants.SCREEN_WIDTH - 40)
        self.y = -20
        self.vitesse = random.uniform(120, 220)
        self.couleur = random.choice(COULEURS_BONBONS)
        self.rayon = 12

    def mettre_a_jour(self, dt):
        self.y += self.vitesse * dt


class ScèneMiniJeu(Scene):
    """Écran de mini-jeu accessible depuis la scène principale."""

    def a_entree(self, **kwargs):
        self.panier_x = constants.SCREEN_WIDTH // 2
        self.bonbons = []
        self.temps_ecoule = 0.0
        self.temps_restant = DUREE_PARTIE
        self.score = 0
        self._intervalle_apparition = 0.6
        self._chrono_apparition = 0.0
        self._police = pygame.font.SysFont("arial", 20, bold=True)
        self._termine = False

    def gerer_evenement(self, evenement):
        if evenement.type == pygame.MOUSEMOTION:
            self.panier_x = evenement.pos[0]
        if evenement.type == pygame.KEYDOWN and evenement.key == pygame.K_ESCAPE:
            self._quitter_mini_jeu()

    def mettre_a_jour(self, dt):
        if self._termine:
            return

        self.temps_restant -= dt
        if self.temps_restant <= 0:
            self._quitter_mini_jeu()
            return

        self._chrono_apparition += dt
        if self._chrono_apparition >= self._intervalle_apparition:
            self._chrono_apparition = 0.0
            self.bonbons.append(Bonbon())

        panier_rect = pygame.Rect(self.panier_x - 35, constants.SCREEN_HEIGHT - 60, 70, 24)

        for bonbon in self.bonbons:
            bonbon.mettre_a_jour(dt)

        bonbons_restants = []
        for bonbon in self.bonbons:
            if panier_rect.collidepoint(bonbon.x, bonbon.y):
                self.score += 1
                continue
            if bonbon.y > constants.SCREEN_HEIGHT + 20:
                continue
            bonbons_restants.append(bonbon)
        self.bonbons = bonbons_restants

    def _quitter_mini_jeu(self):
        """Convertit le score en bonheur puis retourne à la scène principale (avec transition)."""
        if self._termine:
            return
        self._termine = True
        tama_ctrl = self.controller_jeu.tama_ctrl
        tama_ctrl.tamagotchi.mood = min(100, tama_ctrl.tamagotchi.mood + min(30, self.score * 3))
        self.controller_jeu.changer_scene_avec_transition(constants.NomScene.PRINCIPALE.value)

    def dessiner(self, surface):
        surface.fill(colors.JAUNE_DOUX)

        panier_rect = pygame.Rect(self.panier_x - 35, constants.SCREEN_HEIGHT - 60, 70, 24)
        shapes.rect_arrondi(surface, panier_rect, colors.LAVANDE, rayon=10,
                             largeur_bord=3, couleur_bord=colors.BRUN_CONTOUR)

        for bonbon in self.bonbons:
            pygame.draw.circle(surface, bonbon.couleur, (int(bonbon.x), int(bonbon.y)), bonbon.rayon)
            pygame.draw.circle(surface, colors.BRUN_CONTOUR, (int(bonbon.x), int(bonbon.y)), bonbon.rayon, 2)

        texte_score = self._police.render(f"Score : {self.score}", True, colors.NOIR_DOUX)
        surface.blit(texte_score, (20, 20))

        texte_temps = self._police.render(f"Temps : {max(0, int(self.temps_restant))}s", True, colors.NOIR_DOUX)
        surface.blit(texte_temps, (constants.SCREEN_WIDTH - 160, 20))

        texte_aide = pygame.font.SysFont("arial", 14).render(
            "Déplace la souris pour attraper les bonbons - Échap pour quitter",
            True, colors.GRIS_DOUX
        )
        surface.blit(texte_aide, (20, constants.SCREEN_HEIGHT - 24))
