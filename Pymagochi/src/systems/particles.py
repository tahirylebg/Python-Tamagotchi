"""
Système de particules réutilisable : cœurs (nourrir/câliner), étoiles/confettis (level-up).
Chaque particule a une durée de vie et se déplace selon une vitesse + gravité légère.
"""

import random

from src.utils import shapes


class Particule:
    """Une particule unique : position, vitesse, durée de vie, forme et couleur."""

    def __init__(self, position, vitesse, duree_vie, forme, couleur, taille):
        self.x, self.y = position
        self.vx, self.vy = vitesse
        self.duree_vie = duree_vie
        self.age = 0.0
        self.forme = forme  # "coeur" ou "etoile"
        self.couleur = couleur
        self.taille = taille

    @property
    def vivante(self):
        return self.age < self.duree_vie

    def mettre_a_jour(self, dt):
        self.age += dt
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy -= 18 * dt  # légère "anti-gravité" pour un flottement vers le haut

    def dessiner(self, surface):
        ratio_restant = max(0.0, 1 - self.age / self.duree_vie)
        taille_actuelle = self.taille * ratio_restant
        if taille_actuelle <= 0.5:
            return

        if self.forme == "coeur":
            shapes.coeur(surface, (self.x, self.y), taille_actuelle, self.couleur)
        else:
            shapes.etoile(surface, (self.x, self.y), taille_actuelle, self.couleur)


class SystemeParticules:
    """Gère l'ensemble des particules actives à l'écran."""

    def __init__(self):
        self.particules = []

    def emettre_coeurs(self, position, couleur, quantite=6):
        for _ in range(quantite):
            vitesse = (random.uniform(-20, 20), random.uniform(-60, -30))
            duree = random.uniform(0.8, 1.4)
            taille = random.uniform(10, 16)
            decalage = (position[0] + random.uniform(-15, 15), position[1] + random.uniform(-10, 10))
            self.particules.append(Particule(decalage, vitesse, duree, "coeur", couleur, taille))

    def emettre_confettis(self, position, couleurs, quantite=18):
        for _ in range(quantite):
            vitesse = (random.uniform(-80, 80), random.uniform(-140, -60))
            duree = random.uniform(1.0, 1.8)
            taille = random.uniform(6, 11)
            couleur = random.choice(couleurs)
            self.particules.append(Particule(position, vitesse, duree, "etoile", couleur, taille))

    def mettre_a_jour(self, dt):
        for particule in self.particules:
            particule.mettre_a_jour(dt)
        self.particules = [p for p in self.particules if p.vivante]

    def dessiner(self, surface):
        for particule in self.particules:
            particule.dessiner(surface)
