"""
Fonctions d'easing + petit système de Tween basé sur le delta-time.
Toute animation du jeu doit passer par ici : jamais de mouvement linéaire brut.
"""

import math


def lerp(a, b, t):
    """Interpolation linéaire simple entre a et b (t entre 0 et 1)."""
    return a + (b - a) * t


def ease_out_quad(t):
    return 1 - (1 - t) * (1 - t)


def ease_in_out_quad(t):
    if t < 0.5:
        return 2 * t * t
    return 1 - pow(-2 * t + 2, 2) / 2


def ease_out_back(t, depassement=1.70158):
    """Effet de rebond léger en fin d'animation (utilisé pour les pop-in)."""
    c1 = depassement
    c3 = c1 + 1
    return 1 + c3 * pow(t - 1, 3) + c1 * pow(t - 1, 2)


def oscillation(temps_ecoule, periode, amplitude=1.0):
    """Oscillation sinusoïdale continue (respiration, flottement) basée sur le temps écoulé."""
    return math.sin((temps_ecoule / periode) * 2 * math.pi) * amplitude


class Tween:
    """
    Anime une valeur de `depart` vers `arrivee` en `duree` secondes,
    en appliquant une fonction d'easing. Mis à jour via update(dt).
    """

    def __init__(self, depart, arrivee, duree, fonction_easing=ease_in_out_quad, au_terme=None):
        self.depart = depart
        self.arrivee = arrivee
        self.duree = max(0.0001, duree)
        self.fonction_easing = fonction_easing
        self.au_terme = au_terme
        self.temps = 0.0
        self.valeur = depart
        self.termine = False

    def mettre_a_jour(self, dt):
        if self.termine:
            return self.valeur

        self.temps += dt
        t = min(1.0, self.temps / self.duree)
        self.valeur = lerp(self.depart, self.arrivee, self.fonction_easing(t))

        if t >= 1.0:
            self.termine = True
            if self.au_terme:
                self.au_terme()

        return self.valeur


class ValeurLissee:
    """
    Valeur qui suit progressivement une cible via lerp à chaque frame
    (utilisé pour les barres de stats : jamais de saut instantané).
    """

    def __init__(self, valeur_initiale, vitesse=6.0):
        self.valeur = float(valeur_initiale)
        self.cible = float(valeur_initiale)
        self.vitesse = vitesse  # plus grand = rattrape la cible plus vite

    def definir_cible(self, cible):
        self.cible = float(cible)

    def mettre_a_jour(self, dt):
        t = min(1.0, dt * self.vitesse)
        self.valeur = lerp(self.valeur, self.cible, t)
        return self.valeur
