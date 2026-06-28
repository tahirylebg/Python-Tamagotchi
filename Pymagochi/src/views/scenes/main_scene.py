"""
Scène principale : le pet kawaii animé sur un fond pastel.
Le HUD et les boutons d'action seront ajoutés aux étapes suivantes.
"""

import pygame

from src.systems.state_machine import Scene
from src.config import colors, constants
from src.views.pet_view import VuePet
from src.views.widgets.stat_bar import BarreStat
from src.views.widgets.button import Bouton
from src.views.widgets.popup import Popup
from src.views.background_view import VueFond
from src.systems.particles import SystemeParticules


class ScenePrincipale(Scene):
    """Écran de jeu principal : pet, HUD de stats et boutons d'action."""

    def a_entree(self, **kwargs):
        self.centre_pet = (constants.SCREEN_WIDTH // 2, constants.SCREEN_HEIGHT // 2 + 10)
        self.vue_pet = VuePet(self.centre_pet)
        self.particules = SystemeParticules()
        self.vue_fond = VueFond()
        self._derniere_etape = self.controller_jeu.tama_ctrl.tamagotchi.etape
        self.popup_actuelle = None

        self._creer_hud()
        self._creer_boutons()

    def _creer_hud(self):
        """Crée les 4 barres de stats alignées en haut de l'écran."""
        largeur_barre = 180
        marge = 20
        y = 30

        self.barres = {
            'hunger': BarreStat((marge, y), (largeur_barre, 18), colors.BARRE_FAIM, "Faim"),
            'mood': BarreStat((marge + largeur_barre + 30, y), (largeur_barre, 18), colors.BARRE_BONHEUR, "Bonheur"),
            'energy': BarreStat((marge + (largeur_barre + 30) * 2, y), (largeur_barre, 18), colors.BARRE_ENERGIE, "Énergie"),
            'cleanliness': BarreStat((marge + (largeur_barre + 30) * 3, y), (largeur_barre, 18), colors.BARRE_PROPRETE, "Propreté"),
        }

    def _creer_boutons(self):
        """Crée la rangée de boutons d'action en bas de l'écran."""
        largeur_bouton, hauteur_bouton = 140, 48
        espacement = 16
        nb_boutons = 6
        largeur_totale = nb_boutons * largeur_bouton + (nb_boutons - 1) * espacement
        x_depart = (constants.SCREEN_WIDTH - largeur_totale) // 2
        y = constants.SCREEN_HEIGHT - 80

        libelles_et_callbacks = [
            ("Nourrir", self._action_nourrir),
            ("Jouer", self._action_jouer),
            ("Dormir", self._action_dormir),
            ("Laver", self._action_laver),
            ("Câliner", self._action_caliner),
            ("Mini-jeu", self._action_minijeu),
        ]

        self.boutons = []
        for i, (libelle, callback) in enumerate(libelles_et_callbacks):
            x = x_depart + i * (largeur_bouton + espacement)
            bouton = Bouton((x, y, largeur_bouton, hauteur_bouton), libelle, au_clic=callback)
            self.boutons.append(bouton)

    def _action_nourrir(self):
        self.controller_jeu.tama_ctrl.feed()
        self.vue_pet.declencher_rebond()
        self.particules.emettre_coeurs(self.centre_pet, colors.ROSE_VIF)
        self.controller_jeu.son.jouer('manger')

    def _action_jouer(self):
        self.controller_jeu.tama_ctrl.play()
        self.vue_pet.declencher_rebond()
        self.controller_jeu.son.jouer('jouer')

    def _action_dormir(self):
        self.controller_jeu.tama_ctrl.basculer_sommeil()

    def _action_laver(self):
        self.controller_jeu.tama_ctrl.clean()
        self.vue_pet.declencher_rebond()

    def _action_caliner(self):
        self.controller_jeu.tama_ctrl.cuddle()
        self.vue_pet.declencher_rebond()
        self.particules.emettre_coeurs(self.centre_pet, colors.VIOLET_VIF)
        self.controller_jeu.son.jouer('caliner')

    def _action_minijeu(self):
        self.controller_jeu.changer_scene_avec_transition(constants.NomScene.MINIJEU.value)

    def gerer_evenement(self, evenement):
        for bouton in self.boutons:
            bouton.gerer_evenement(evenement)

    def mettre_a_jour(self, dt):
        self.controller_jeu.tama_ctrl.mettre_a_jour_temps_reel(dt)
        self.vue_pet.mettre_a_jour(dt)
        self.particules.mettre_a_jour(dt)

        tama = self.controller_jeu.tama_ctrl.tamagotchi

        if tama.etape != self._derniere_etape:
            self.particules.emettre_confettis(
                self.centre_pet, [colors.JAUNE_VIF, colors.VERT_VIF, colors.VIOLET_VIF, colors.ROSE_VIF]
            )
            self.popup_actuelle = Popup(
                (constants.SCREEN_WIDTH // 2, 140),
                "Évolution !",
                f"{tama.name} est maintenant {tama.etape.value} !"
            )
            self.controller_jeu.son.jouer('evolution')
            self._derniere_etape = tama.etape

        if self.popup_actuelle is not None:
            self.popup_actuelle.mettre_a_jour(dt)
            if self.popup_actuelle.terminee:
                self.popup_actuelle = None

        self.barres['hunger'].definir_valeur(100 - tama.hunger)  # affiché "plein" quand peu de faim
        self.barres['mood'].definir_valeur(tama.mood)
        self.barres['energy'].definir_valeur(tama.energy)
        self.barres['cleanliness'].definir_valeur(tama.cleanliness)

        for barre in self.barres.values():
            barre.mettre_a_jour(dt)
        for bouton in self.boutons:
            bouton.mettre_a_jour(dt)

    def dessiner(self, surface):
        self.vue_fond.dessiner(surface)

        tama = self.controller_jeu.tama_ctrl.tamagotchi
        self.vue_pet.dessiner(surface, tama.etape, tama.emotion)
        self.particules.dessiner(surface)

        for barre in self.barres.values():
            barre.dessiner(surface)
        for bouton in self.boutons:
            bouton.dessiner(surface)

        if self.popup_actuelle is not None:
            self.popup_actuelle.dessiner(surface)
