"""
Fond avec dégradé animé suivant un cycle jour/nuit basé sur l'heure réelle.
"""

import datetime

from src.config import colors
from src.systems.animator import lerp
from src.utils import shapes


def _ratio_nuit(heure_decimale):
    """
    Retourne 0.0 (plein jour) à 1.0 (pleine nuit) selon l'heure (0-24).
    Transitions douces autour du lever (6h) et du coucher (20h) du soleil.
    """
    if 8 <= heure_decimale <= 18:
        return 0.0
    if heure_decimale < 6 or heure_decimale > 22:
        return 1.0
    if 6 <= heure_decimale < 8:
        return 1.0 - (heure_decimale - 6) / 2.0
    if 18 < heure_decimale <= 20:
        return (heure_decimale - 18) / 2.0
    return 1.0


class VueFond:
    """Dessine un dégradé vertical qui s'ajuste en fonction de l'heure du joueur."""

    def dessiner(self, surface):
        maintenant = datetime.datetime.now()
        heure_decimale = maintenant.hour + maintenant.minute / 60.0
        ratio_nuit = _ratio_nuit(heure_decimale)

        haut = tuple(int(lerp(colors.JOUR_HAUT[i], colors.NUIT_HAUT[i], ratio_nuit)) for i in range(3))
        bas = tuple(int(lerp(colors.JOUR_BAS[i], colors.NUIT_BAS[i], ratio_nuit)) for i in range(3))

        shapes.degrade_vertical(surface, haut, bas)
