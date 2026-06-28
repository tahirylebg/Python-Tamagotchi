"""
Gestionnaire de sons : volume réglable, tolère l'absence de fichiers audio
(silence sans erreur) en attendant les vrais assets sonores.
"""

import os

import pygame

from src.config.constants import DOSSIER_SOUNDS

NOMS_SONS = {
    'manger': 'manger.wav',
    'jouer': 'jouer.wav',
    'caliner': 'caliner.wav',
    'erreur': 'erreur.wav',
    'evolution': 'evolution.wav',
}


class GestionnaireSon:
    """Charge et joue les effets sonores, avec volume global réglable (0.0 à 1.0)."""

    def __init__(self, volume=0.6):
        try:
            pygame.mixer.init()
            self._mixer_disponible = True
        except pygame.error:
            self._mixer_disponible = False

        self.volume = volume
        self._sons = {}
        self._charger_sons()

    def _charger_sons(self):
        if not self._mixer_disponible:
            return

        for cle, nom_fichier in NOMS_SONS.items():
            chemin = os.path.join(DOSSIER_SOUNDS, nom_fichier)
            if os.path.exists(chemin):
                try:
                    self._sons[cle] = pygame.mixer.Sound(chemin)
                except pygame.error:
                    pass

    def definir_volume(self, volume):
        self.volume = max(0.0, min(1.0, volume))

    def jouer(self, cle):
        """Joue le son associé à `cle` si le fichier a été trouvé, ne fait rien sinon."""
        son = self._sons.get(cle)
        if son is not None:
            son.set_volume(self.volume)
            son.play()
