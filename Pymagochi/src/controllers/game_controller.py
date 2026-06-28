"""
Game Controller - Pilote la fenêtre Pygame, la state machine de scènes
et la boucle de jeu basée sur le delta-time.
"""

import pygame

from src.config import constants
from src.systems.state_machine import MachineAEtats
from src.views.scenes.main_scene import ScenePrincipale
from src.views.scenes.minigame_scene import ScèneMiniJeu
from src.views.widgets.transitions import FonduTransition
from src.systems.sound_manager import GestionnaireSon


class GameController:
    """
    Remplace l'ancienne boucle console : possède la fenêtre Pygame,
    la machine à états des scènes, et orchestre update(dt)/draw() à chaque frame.
    """

    def __init__(self, tamagotchi_controller):
        self.tama_ctrl = tamagotchi_controller

        pygame.init()
        self.ecran = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption(constants.TITRE_FENETRE)
        self.horloge = pygame.time.Clock()
        self.en_cours = True

        self.son = GestionnaireSon()
        self.machine_etats = MachineAEtats()
        self.transition_active = None
        self._enregistrer_scenes()
        self.machine_etats.changer_scene(constants.NomScene.PRINCIPALE.value)

    def _enregistrer_scenes(self):
        """Enregistre toutes les scènes disponibles dans la state machine."""
        self.machine_etats.enregistrer_scene(
            constants.NomScene.PRINCIPALE.value, ScenePrincipale(self)
        )
        self.machine_etats.enregistrer_scene(
            constants.NomScene.MINIJEU.value, ScèneMiniJeu(self)
        )

    def changer_scene_avec_transition(self, nom, duree=0.4, **kwargs):
        """Change de scène avec un fondu, jamais de cut brutal entre deux écrans."""
        surface_depart = self.ecran.copy()
        self.machine_etats.changer_scene(nom, **kwargs)
        self.machine_etats.dessiner(self.ecran)
        surface_arrivee = self.ecran.copy()
        self.transition_active = FonduTransition(surface_depart, surface_arrivee, duree)

    def boucle_jeu(self):
        """Boucle principale : événements -> update(dt) -> dessin, jusqu'à fermeture."""
        while self.en_cours:
            dt = self.horloge.tick(constants.FPS_CIBLE) / 1000.0

            for evenement in pygame.event.get():
                if evenement.type == pygame.QUIT:
                    self.en_cours = False
                elif self.transition_active is None:
                    self.machine_etats.gerer_evenement(evenement)

            self.machine_etats.mettre_a_jour(dt)

            if self.transition_active is not None:
                self.transition_active.mettre_a_jour(dt)
                self.transition_active.dessiner(self.ecran)
                if self.transition_active.terminee:
                    self.transition_active = None
            else:
                self.machine_etats.dessiner(self.ecran)

            pygame.display.flip()

        self.tama_ctrl.save()
        pygame.quit()
