"""
Pymagochi - Tamagotchi virtuel kawaii en Pygame-CE
Point d'entrée : crée le pet, ses contrôleurs, puis lance la fenêtre Pygame.
"""

from src.models.tamagotchi import Tamagotchi
from src.controllers.tamagotchi_controller import TamagotchiController
from src.controllers.game_controller import GameController


def demarrer():
    """Charge une sauvegarde existante, sinon crée un nouveau pet, puis lance la boucle Pygame."""
    tama = TamagotchiController.load()

    if tama is None or not tama.alive:
        tama = Tamagotchi("Tama")

    tama_ctrl = TamagotchiController(tama)
    tama_ctrl.appliquer_decroissance_hors_ligne()  # rattrape le temps passé depuis la dernière session

    game_ctrl = GameController(tama_ctrl)
    game_ctrl.boucle_jeu()


if __name__ == '__main__':
    demarrer()
