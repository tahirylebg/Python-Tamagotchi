"""
Virtual Tamagotchi - Virtual Pet Simulation Game
Python Project - YNOV B2
"""

from src.models.tamagotchi import Tamagotchi
from src.controllers.tamagotchi_controller import TamagotchiController
from src.controllers.game_controller import GameController


# email fix


def main_menu():
    """
    Displays the main game menu
    """
    print("\n" + "🎮" * 25)
    print("✨ VIRTUAL TAMAGOTCHI ✨")
    print("🎮" * 25)
    print("\n1. 🆕 New Game")
    print("2. 💾 Load Game")
    print("3. 🚪 Quit")
    print("\n" + "=" * 50)


def new_game():
    """
    Starts a new game
    """
    print("\n" + "=" * 50)
    name = input("🐾 Give your Tamagotchi a name: ")

    if not name.strip():
        name = "Tama"

    # Create the Tamagotchi
    tama = Tamagotchi(name)

    # Create controllers
    tama_ctrl = TamagotchiController(tama)
    game_ctrl = GameController(tama_ctrl)

    # Start the game
    game_ctrl.game_loop()


def load_game():
    """
    Loads a saved game
    """
    tama = TamagotchiController.load()

    if tama is None:
        print("\n❌ No save file found!")
        input("⏸️  Press Enter to continue...")
        return

    if not tama.alive:
        print(f"\n💀 {tama.name} is dead in the save file...")
        print("Please start a new game.")
        input("⏸️  Press Enter to continue...")
        return

    print(f"\n✅ {tama.name}'s game loaded successfully!")
    input("⏸️  Press Enter to continue...")

    # Create controllers
    tama_ctrl = TamagotchiController(tama)
    game_ctrl = GameController(tama_ctrl)

    # Start the game
    game_ctrl.game_loop()


def main():
    """
    Main game function
    """
    import os

    continue_game = True

    while continue_game:
        # Clear console
        os.system('cls' if os.name == 'nt' else 'clear')

        # Display main menu
        main_menu()

        choice = input("👉 Your choice: ")

        if choice == '1':
            new_game()
        elif choice == '2':
            load_game()
        elif choice == '3':
            print("\n👋 Thanks for playing! See you soon!")
            continue_game = False
        else:
            print("\n❌ Invalid choice!")
            input("⏸️  Press Enter to continue...")


if __name__ == '__main__':
    main()
