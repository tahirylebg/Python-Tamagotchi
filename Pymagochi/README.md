# 🐾 Virtual Tamagotchi

## 📋 Project Overview

Python Project - YNOV B2 - Console-based virtual pet simulation game (Tamagotchi-style).

This game simulates a virtual pet with multiple life gauges that the player must manage to keep their Tamagotchi alive as long as possible.

## 🎮 Game Rules

### Tamagotchi Gauges

Your Tamagotchi has 4 vital gauges:

- **🍖 Hunger** (0-100): 0 = full, 100 = starving → GAME OVER
- **⚡ Energy** (0-100): 0 = exhausted → GAME OVER
- **😊 Mood** (0-100): 0 = depression → GAME OVER
- **✨ Cleanliness** (0-100): 0 = too dirty → GAME OVER

### Available Actions

Each turn, you can perform one action:

1. **🍖 Feed**: Reduces hunger by 30 points, but slightly decreases cleanliness
2. **😴 Sleep**: Increases energy by 40 points, but increases hunger
3. **🎮 Play**: Increases mood by 25 points, but consumes energy (15 points)
4. **🛁 Clean**: Improves cleanliness by 50 points
5. **💾 Save**: Saves your game
6. **🚪 Quit**: Exits the game (with save option)

### Automatic Evolution

After each action, the gauges automatically evolve:
- Hunger: +8 points
- Energy: -5 points
- Mood: -5 points
- Cleanliness: -7 points

### Win/Loss Conditions

**Game Over**: The game ends if any gauge reaches a critical value:
- Hunger ≥ 100
- Energy ≤ 0
- Mood ≤ 0
- Cleanliness ≤ 0

**Objective**: Keep your Tamagotchi alive as long as possible!

## 🚀 How to Run the Program

### Requirements

- Python 3.7 or higher

### Installation

1. Clone the repository or download the files
2. Navigate to the project folder

```bash
cd Pymagochi
```

### Launch

Simply run the main file:

```bash
python main.py
```

## 📁 Project Structure

```
Pymagochi/
│
├── main.py                          # Game entry point
├── test_tamagotchi.py               # Automated tests
├── README.md                         # Documentation
├── savegame.json                     # Save file (created automatically)
│
└── src/
    ├── __init__.py
    │
    ├── models/                       # Data classes
    │   ├── __init__.py
    │   └── tamagotchi.py            # Tamagotchi class
    │
    └── controllers/                  # Business logic and controllers
        ├── __init__.py
        ├── tamagotchi_controller.py # Tamagotchi actions controller
        └── game_controller.py       # Game loop controller
```

## 🎯 Features

✅ Gauge system with automatic evolution  
✅ Interactive actions (feed, sleep, play, clean)  
✅ Visual gauge display with colored bars  
✅ Save/load system in JSON  
✅ Automatic game over detection  
✅ Clear and intuitive console interface  
✅ Main menu with new game or load options  

## 💡 Gameplay Tips

- Monitor **hunger** and **energy** as priorities
- Play regularly to keep **mood** high
- Don't forget to **clean** your Tamagotchi regularly
- Save often to avoid losing your progress!
- The **Sleep** action increases hunger, so plan to feed afterwards
- The **Play** action consumes energy, don't do it too often without rest

## 🛠️ Technologies Used

- Python 3
- JSON (for saving)
- Standard Python modules (os, json)

## 👥 Authors

Project completed as part of the Python course - YNOV B2

## 📝 License

Educational Project - YNOV 2025

