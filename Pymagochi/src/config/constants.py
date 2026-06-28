"""
Constantes globales du jeu : résolution, FPS, chemins, énumérations.
"""

from enum import Enum
import os

# --- Fenêtre ---
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 600
FPS_CIBLE = 60  # Utilisé uniquement pour limiter le CPU, jamais pour la logique (delta-time partout)
TITRE_FENETRE = "Pymagochi"

# --- Chemins ---
RACINE_PROJET = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOSSIER_ASSETS = os.path.join(RACINE_PROJET, "assets")
DOSSIER_FONTS = os.path.join(DOSSIER_ASSETS, "fonts")
DOSSIER_SPRITES = os.path.join(DOSSIER_ASSETS, "sprites")
DOSSIER_SOUNDS = os.path.join(DOSSIER_ASSETS, "sounds")
FICHIER_SAUVEGARDE = os.path.join(RACINE_PROJET, "savegame.json")

# Police kawaii à privilégier si présente dans assets/fonts (sinon fallback police système)
NOM_FICHIER_POLICE = "Fredoka-Regular.ttf"


class Etape(Enum):
    """Étapes d'évolution du pet."""
    BEBE = "bebe"
    ADO = "ado"
    ADULTE = "adulte"


class Emotion(Enum):
    """États émotionnels visibles sur le visage du pet."""
    CONTENT = "content"
    TRISTE = "triste"
    FAIM = "faim"
    ENDORMI = "endormi"
    JOUE = "joue"
    SALE = "sale"


class TypeAction(Enum):
    """Actions que le joueur peut déclencher."""
    NOURRIR = "nourrir"
    JOUER = "jouer"
    DORMIR = "dormir"
    LAVER = "laver"
    CALINER = "caliner"


class NomScene(Enum):
    """Identifiants des scènes pour la state machine."""
    SPLASH = "splash"
    PRINCIPALE = "principale"
    PARAMETRES = "parametres"
    MINIJEU = "minijeu"
