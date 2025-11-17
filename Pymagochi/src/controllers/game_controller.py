"""
Game Controller - Manages menu and main game loop
"""

import os


class GameController:
    """
    Manages the game loop and player interactions
    """

    def __init__(self, tamagotchi_controller):
        """
        Initializes the game controller

        Args:
            tamagotchi_controller: TamagotchiController instance
        """
        self.tama_ctrl = tamagotchi_controller

    def display_menu(self):
        """
        Displays the available actions menu
        """
        print("\n" + "=" * 50)
        print("🎮 WHAT DO YOU WANT TO DO?")
        print("=" * 50)
        print("1. 🍖 Feed")
        print("2. 😴 Sleep")
        print("3. 🎮 Play")
        print("4. 🛁 Clean")
        print("5. 💾 Save")
        print("6. 🚪 Quit")
        print("=" * 50)

    def process_action(self, choice):
        """
        Processes the player's chosen action

        Args:
            choice (str): Player's choice

        Returns:
            bool: True to continue, False to quit
        """
        if choice == '1':
            print(self.tama_ctrl.feed())
            return True

        elif choice == '2':
            print(self.tama_ctrl.sleep())
            return True

        elif choice == '3':
            print(self.tama_ctrl.play())
            return True

        elif choice == '4':
            print(self.tama_ctrl.clean())
            return True

        elif choice == '5':
            print(self.tama_ctrl.save())
            return True

        elif choice == '6':
            response = input("\n⚠️ Do you want to save before quitting? (y/n): ")
            if response.lower() in ['y', 'yes', 'o', 'oui']:
                print(self.tama_ctrl.save())
            print(f"\n👋 Goodbye! {self.tama_ctrl.tamagotchi.name} says see you soon!")
            return False

        else:
            print("❌ Invalid choice! Please choose an option between 1 and 6.")
            return True

    def game_loop(self):
        """
        Main game loop
        """
        print("\n" + "🌟" * 25)
        print(f"✨ Welcome to {self.tama_ctrl.tamagotchi.name}'s world! ✨")
        print("🌟" * 25)

        continue_game = True

        while continue_game and self.tama_ctrl.tamagotchi.alive:
            # Display status
            print(self.tama_ctrl.display_status())

            # Display menu
            self.display_menu()

            # Get player's choice
            choice = input("\n👉 Your choice: ")

            # Process action
            continue_game = self.process_action(choice)

            # If continuing, evolve the Tamagotchi
            if continue_game and choice in ['1', '2', '3', '4']:
                self.tama_ctrl.auto_evolution()

                # Check game over
                dead, reason = self.tama_ctrl.check_game_over()
                if dead:
                    print(self.tama_ctrl.display_status())
                    print("\n" + "💀" * 25)
                    print(reason)
                    print(f"Your {self.tama_ctrl.tamagotchi.name} lived {self.tama_ctrl.tamagotchi.age} turns.")
                    print("💀" * 25)
                    break

            # Visual pause
            input("\n⏸️  Press Enter to continue...")
            self.clear_console()

        if continue_game:
            print("\n🎮 Thanks for playing!")

    @staticmethod
    def clear_console():
        """
        Clears the console (compatible with Windows and Unix)
        """
        os.system('cls' if os.name == 'nt' else 'clear')
