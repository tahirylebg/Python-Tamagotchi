"""
Tamagotchi Class - Data model for the virtual pet
"""

import time

from src.config.constants import Etape, Emotion

# Âge (en tours OU en secondes réelles cumulées selon le mode) à partir duquel le pet évolue
AGE_PASSAGE_ADO = 20
AGE_PASSAGE_ADULTE = 60


class Tamagotchi:
    """
    Represents a virtual pet with its life gauges
    """

    def __init__(self, name="Tama"):
        """
        Initializes a new Tamagotchi

        Args:
            name (str): The Tamagotchi's name
        """
        self.name = name
        self.hunger = 50  # 0 = full, 100 = starving -> game over
        self.energy = 100  # 0 = exhausted -> game over
        self.mood = 50  # 0 = depression -> game over
        self.cleanliness = 100  # 0 = too dirty -> game over
        self.age = 0  # Number of turns played
        self.alive = True

        # --- Champs utilisés par la version Pygame (front kawaii) ---
        self.dernier_horodatage = time.time()  # Pour calculer la décroissance même hors-ligne
        self.en_train_de_dormir = False

    @property
    def etape(self):
        """Étape d'évolution du pet en fonction de son âge."""
        if self.age >= AGE_PASSAGE_ADULTE:
            return Etape.ADULTE
        if self.age >= AGE_PASSAGE_ADO:
            return Etape.ADO
        return Etape.BEBE

    @property
    def emotion(self):
        """Émotion dominante affichée sur le visage, déduite des jauges actuelles."""
        if self.en_train_de_dormir:
            return Emotion.ENDORMI
        if self.hunger >= 70:
            return Emotion.FAIM
        if self.cleanliness <= 25:
            return Emotion.SALE
        if self.mood <= 25:
            return Emotion.TRISTE
        return Emotion.CONTENT

    def to_dict(self):
        """
        Converts the Tamagotchi to a dictionary for saving

        Returns:
            dict: Dictionary containing all Tamagotchi data
        """
        return {
            'name': self.name,
            'hunger': self.hunger,
            'energy': self.energy,
            'mood': self.mood,
            'cleanliness': self.cleanliness,
            'age': self.age,
            'alive': self.alive,
            'dernier_horodatage': self.dernier_horodatage,
        }

    @staticmethod
    def from_dict(data):
        """
        Creates a Tamagotchi from a dictionary

        Args:
            data (dict): Dictionary containing Tamagotchi data

        Returns:
            Tamagotchi: Instance created from the data
        """
        tama = Tamagotchi(data['name'])
        tama.hunger = data['hunger']
        tama.energy = data['energy']
        tama.mood = data['mood']
        tama.cleanliness = data['cleanliness']
        tama.age = data['age']
        tama.alive = data['alive']
        tama.dernier_horodatage = data.get('dernier_horodatage', time.time())
        return tama
