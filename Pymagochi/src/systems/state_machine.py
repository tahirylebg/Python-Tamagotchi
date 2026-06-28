"""
Machine à états générique pour piloter les scènes du jeu.
Aucune logique de jeu ici : uniquement la mécanique de transition.
"""


class Scene:
    """
    Classe de base pour toute scène (écran) du jeu.
    Chaque scène reçoit le GameController pour accéder aux données/actions partagées.
    """

    def __init__(self, controller_jeu):
        self.controller_jeu = controller_jeu

    def a_entree(self, **kwargs):
        """Appelé au moment où la scène devient active."""
        pass

    def a_sortie(self):
        """Appelé au moment où la scène est quittée."""
        pass

    def gerer_evenement(self, evenement):
        """Traite un évènement Pygame (clic, touche, etc.)."""
        pass

    def mettre_a_jour(self, dt):
        """Met à jour la logique de la scène. dt = temps écoulé en secondes."""
        pass

    def dessiner(self, surface):
        """Dessine la scène sur la surface fournie."""
        pass


class MachineAEtats:
    """
    Gère la scène active et les transitions entre scènes.
    Les scènes sont enregistrées par nom puis activées via `changer_scene`.
    """

    def __init__(self):
        self._scenes = {}
        self.scene_active = None
        self.nom_scene_active = None

    def enregistrer_scene(self, nom, scene):
        """Ajoute une scène à la machine sous un nom donné."""
        self._scenes[nom] = scene

    def changer_scene(self, nom, **kwargs):
        """Quitte la scène active (si elle existe) et active la nouvelle."""
        if nom not in self._scenes:
            raise ValueError(f"Scène inconnue : {nom}")

        if self.scene_active is not None:
            self.scene_active.a_sortie()

        self.scene_active = self._scenes[nom]
        self.nom_scene_active = nom
        self.scene_active.a_entree(**kwargs)

    def gerer_evenement(self, evenement):
        if self.scene_active is not None:
            self.scene_active.gerer_evenement(evenement)

    def mettre_a_jour(self, dt):
        if self.scene_active is not None:
            self.scene_active.mettre_a_jour(dt)

    def dessiner(self, surface):
        if self.scene_active is not None:
            self.scene_active.dessiner(surface)
