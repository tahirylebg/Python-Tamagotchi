"""
Tamagotchi Controller - Contains all Tamagotchi management methods
"""

import json
import os
import time


# Vitesses de décroissance par seconde réelle (utilisées par mettre_a_jour_temps_reel)
VITESSE_FAIM_PAR_SEC = 100 / (8 * 60)        # faim pleine (100) en ~8 minutes éveillé
VITESSE_ENERGIE_PAR_SEC = 100 / (12 * 60)    # énergie épuisée en ~12 minutes éveillé
VITESSE_HUMEUR_PAR_SEC = 100 / (15 * 60)     # humeur au plus bas en ~15 minutes sans interaction
VITESSE_PROPRETE_PAR_SEC = 100 / (18 * 60)   # propreté au plus bas en ~18 minutes
VITESSE_ENERGIE_RECUPERATION_PAR_SEC = 100 / (3 * 60)  # récupère toute l'énergie en ~3 minutes de sommeil


class TamagotchiController:
    """
    Manages all actions and logic for the Tamagotchi
    """

    def __init__(self, tamagotchi):
        """
        Initializes the controller with a Tamagotchi

        Args:
            tamagotchi: Tamagotchi instance to manage
        """
        self.tamagotchi = tamagotchi

    def feed(self):
        """
        Feeds the Tamagotchi, reduces hunger
        """
        self.tamagotchi.hunger = max(0, self.tamagotchi.hunger - 30)
        self.tamagotchi.cleanliness = max(0, self.tamagotchi.cleanliness - 5)
        return f"{self.tamagotchi.name} ate! Hunger: {self.tamagotchi.hunger}"

    def sleep(self):
        """
        Makes the Tamagotchi sleep, restores energy
        """
        self.tamagotchi.energy = min(100, self.tamagotchi.energy + 40)
        self.tamagotchi.hunger = min(100, self.tamagotchi.hunger + 10)
        self.tamagotchi.cleanliness = max(0, self.tamagotchi.cleanliness - 10)
        return f"{self.tamagotchi.name} slept! Energy: {self.tamagotchi.energy}"

    def play(self):
        """
        Plays with the Tamagotchi, improves mood but consumes energy
        """
        if self.tamagotchi.energy < 10:
            return f"{self.tamagotchi.name} is too tired to play!"

        self.tamagotchi.mood = min(100, self.tamagotchi.mood + 25)
        self.tamagotchi.energy = max(0, self.tamagotchi.energy - 15)
        self.tamagotchi.hunger = min(100, self.tamagotchi.hunger + 10)
        self.tamagotchi.cleanliness = max(0, self.tamagotchi.cleanliness - 5)
        return f"{self.tamagotchi.name} had fun! Mood: {self.tamagotchi.mood}"

    def clean(self):
        """
        Cleans the Tamagotchi, improves cleanliness
        """
        self.tamagotchi.cleanliness = min(100, self.tamagotchi.cleanliness + 50)
        self.tamagotchi.mood = max(0, self.tamagotchi.mood - 5)
        return f"{self.tamagotchi.name} is all clean! Cleanliness: {self.tamagotchi.cleanliness}"

    def cuddle(self):
        """
        Câline le Tamagotchi : améliore l'humeur sans coût, utilisé pour le bouton "Câliner".
        """
        self.tamagotchi.mood = min(100, self.tamagotchi.mood + 10)
        return f"{self.tamagotchi.name} ronronne de bonheur ! Humeur: {self.tamagotchi.mood}"

    def basculer_sommeil(self):
        """
        Démarre ou arrête le sommeil du pet (utilisé par le bouton "Dormir" côté Pygame).
        Pendant le sommeil, l'énergie remonte et la faim progresse plus lentement via
        mettre_a_jour_temps_reel.
        """
        self.tamagotchi.en_train_de_dormir = not self.tamagotchi.en_train_de_dormir
        return self.tamagotchi.en_train_de_dormir

    def mettre_a_jour_temps_reel(self, dt):
        """
        Fait décroître les jauges en fonction du temps réel écoulé (dt en secondes),
        utilisé par la boucle Pygame à chaque frame (jamais lié au framerate).
        """
        tama = self.tamagotchi

        if tama.en_train_de_dormir:
            tama.energy = min(100, tama.energy + VITESSE_ENERGIE_RECUPERATION_PAR_SEC * dt)
            tama.hunger = min(100, tama.hunger + (VITESSE_FAIM_PAR_SEC * 0.4) * dt)
            if tama.energy >= 100:
                tama.en_train_de_dormir = False
        else:
            tama.hunger = min(100, tama.hunger + VITESSE_FAIM_PAR_SEC * dt)
            tama.energy = max(0, tama.energy - VITESSE_ENERGIE_PAR_SEC * dt)

        tama.mood = max(0, tama.mood - VITESSE_HUMEUR_PAR_SEC * dt)
        tama.cleanliness = max(0, tama.cleanliness - VITESSE_PROPRETE_PAR_SEC * dt)
        tama.age += dt / 60.0  # âge exprimé en minutes vécues, utilisé pour l'évolution
        tama.dernier_horodatage = time.time()

    def appliquer_decroissance_hors_ligne(self):
        """
        Au chargement d'une sauvegarde, applique en un seul coup la décroissance
        correspondant au temps réel écoulé depuis `dernier_horodatage`.
        """
        secondes_ecoulees = max(0.0, time.time() - self.tamagotchi.dernier_horodatage)
        # Plafonné à 2h pour éviter une mort immédiate après une très longue absence
        secondes_ecoulees = min(secondes_ecoulees, 2 * 60 * 60)
        self.mettre_a_jour_temps_reel(secondes_ecoulees)

    def auto_evolution(self):
        """
        Automatically evolves the gauges each turn
        """
        self.tamagotchi.hunger = min(100, self.tamagotchi.hunger + 8)
        self.tamagotchi.energy = max(0, self.tamagotchi.energy - 5)
        self.tamagotchi.mood = max(0, self.tamagotchi.mood - 5)
        self.tamagotchi.cleanliness = max(0, self.tamagotchi.cleanliness - 7)
        self.tamagotchi.age += 1

    def check_game_over(self):
        """
        Checks if the Tamagotchi is dead (game over)

        Returns:
            tuple: (bool, str) - (is dead, reason)
        """
        if self.tamagotchi.hunger >= 100:
            self.tamagotchi.alive = False
            return True, f"{self.tamagotchi.name} died of starvation..."

        if self.tamagotchi.energy <= 0:
            self.tamagotchi.alive = False
            return True, f"{self.tamagotchi.name} died of exhaustion..."

        if self.tamagotchi.mood <= 0:
            self.tamagotchi.alive = False
            return True, f"{self.tamagotchi.name} died of depression..."

        if self.tamagotchi.cleanliness <= 0:
            self.tamagotchi.alive = False
            return True, f"{self.tamagotchi.name} died of illness (too dirty)..."

        return False, ""

    def display_status(self):
        """
        Displays the current Tamagotchi status

        Returns:
            str: Formatted string with complete status
        """
        separator = "=" * 50

        status = f"\n{separator}\n"
        status += f"Pet: {self.tamagotchi.name} - Age: {self.tamagotchi.age} turns\n"
        status += f"{separator}\n"
        status += f"Hunger:      {self._gauge_bar(self.tamagotchi.hunger, inverse=True)} {self.tamagotchi.hunger}/100\n"
        status += f"Energy:      {self._gauge_bar(self.tamagotchi.energy)} {self.tamagotchi.energy}/100\n"
        status += f"Mood:        {self._gauge_bar(self.tamagotchi.mood)} {self.tamagotchi.mood}/100\n"
        status += f"Cleanliness: {self._gauge_bar(self.tamagotchi.cleanliness)} {self.tamagotchi.cleanliness}/100\n"
        status += f"{separator}\n"

        return status

    def _gauge_bar(self, value, inverse=False):
        """
        Creates a visual bar to represent a gauge

        Args:
            value (int): Gauge value (0-100)
            inverse (bool): If True, red = good, green = bad (for hunger)

        Returns:
            str: Colored visual bar
        """
        num_blocks = int(value / 10)
        bar = "#" * num_blocks + "-" * (10 - num_blocks)

        # ANSI colors (may not work on all Windows terminals)
        if inverse:
            if value >= 70:
                color = "\033[91m"  # Red
            elif value >= 40:
                color = "\033[93m"  # Yellow
            else:
                color = "\033[92m"  # Green
        else:
            if value <= 30:
                color = "\033[91m"  # Red
            elif value <= 60:
                color = "\033[93m"  # Yellow
            else:
                color = "\033[92m"  # Green

        reset = "\033[0m"

        return f"{color}{bar}{reset}"

    def save(self, filename="savegame.json"):
        """
        Saves the Tamagotchi state to a JSON file

        Args:
            filename (str): Save file name
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.tamagotchi.to_dict(), f, indent=4, ensure_ascii=False)
            return f"Game saved to {filename}"
        except Exception as e:
            return f"Error while saving: {e}"

    @staticmethod
    def load(filename="savegame.json"):
        """
        Loads a Tamagotchi from a JSON file

        Args:
            filename (str): Save file name

        Returns:
            Tamagotchi or None: Loaded Tamagotchi or None if error
        """
        if not os.path.exists(filename):
            return None

        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)

            from src.models.tamagotchi import Tamagotchi
            return Tamagotchi.from_dict(data)
        except Exception as e:
            print(f"Error while loading: {e}")
            return None
