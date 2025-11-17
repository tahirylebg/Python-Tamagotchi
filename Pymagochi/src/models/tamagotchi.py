"""
Tamagotchi Class - Data model for the virtual pet
"""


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
            'alive': self.alive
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
        return tama
