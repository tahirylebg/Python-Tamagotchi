"""
Helpers de dessin vectoriel partagés par le pet, l'UI et les fonds.
Tout est dessiné en code (pas d'images) pour rester cohérent en attendant les vrais assets.
"""

import pygame


def degrade_vertical(surface, couleur_haut, couleur_bas):
    """Dessine un dégradé vertical sur toute la surface fournie."""
    largeur, hauteur = surface.get_size()
    for y in range(hauteur):
        t = y / max(1, hauteur - 1)
        r = int(couleur_haut[0] + (couleur_bas[0] - couleur_haut[0]) * t)
        g = int(couleur_haut[1] + (couleur_bas[1] - couleur_haut[1]) * t)
        b = int(couleur_haut[2] + (couleur_bas[2] - couleur_haut[2]) * t)
        pygame.draw.line(surface, (r, g, b), (0, y), (largeur, y))


def rect_arrondi(surface, rect, couleur, rayon=16, largeur_bord=0, couleur_bord=None):
    """Rectangle aux coins arrondis, avec bord optionnel (jamais d'angles vifs)."""
    pygame.draw.rect(surface, couleur, rect, border_radius=rayon)
    if largeur_bord > 0 and couleur_bord is not None:
        pygame.draw.rect(surface, couleur_bord, rect, width=largeur_bord, border_radius=rayon)


def ombre_douce(surface, rect, decalage=(0, 4), couleur=(0, 0, 0, 40), rayon=16):
    """Ombre légère semi-transparente sous un élément (boutons, cartes...)."""
    ombre_surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    pygame.draw.rect(ombre_surf, couleur, ombre_surf.get_rect(), border_radius=rayon)
    surface.blit(ombre_surf, (rect.x + decalage[0], rect.y + decalage[1]))


def blob(surface, centre, rayon_x, rayon_y, couleur):
    """Forme ovale douce utilisée pour le corps du pet, les joues, etc."""
    rect = pygame.Rect(0, 0, rayon_x * 2, rayon_y * 2)
    rect.center = centre
    pygame.draw.ellipse(surface, couleur, rect)


def coeur(surface, centre, taille, couleur):
    """Petit cœur plein utilisé pour les effets de câlin/nourrissage."""
    x, y = centre
    r = taille / 2
    pygame.draw.circle(surface, couleur, (int(x - r / 2), int(y)), int(r / 2))
    pygame.draw.circle(surface, couleur, (int(x + r / 2), int(y)), int(r / 2))
    points = [(x - r, y), (x + r, y), (x, y + r * 1.3)]
    pygame.draw.polygon(surface, couleur, points)


def etoile(surface, centre, taille, couleur):
    """Petite étoile à 4 branches utilisée pour les confettis de level-up."""
    x, y = centre
    points = [
        (x, y - taille), (x + taille * 0.25, y - taille * 0.25),
        (x + taille, y), (x + taille * 0.25, y + taille * 0.25),
        (x, y + taille), (x - taille * 0.25, y + taille * 0.25),
        (x - taille, y), (x - taille * 0.25, y - taille * 0.25),
    ]
    pygame.draw.polygon(surface, couleur, points)
