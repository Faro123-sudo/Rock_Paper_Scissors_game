# Rock Paper Scissors Battle Simulation

A dynamic Rock-Paper-Scissors simulation game built with Pygame where entities move around a grid, collide, and convert based on classic game rules.

## Description

This is an interactive simulation inspired by the cyclic nature of Rock-Paper-Scissors. Players control one entity while AI entities move randomly around the screen. When entities collide, they convert according to the rules:
- Rock 🪨 beats Scissors ✂️
- Scissors ✂️ beats Paper 📄
- Paper 📄 beats Rock 🪨

The game features live population counters and ends when one type dominates or the player's entity is defeated.

## Features

- **Interactive Gameplay**: Control your entity with WASD or arrow keys
- **Real-time Simulation**: Watch AI entities move and interact autonomously
- **Visual Feedback**: Emojis represent each type (🪨 Rock, 📄 Paper, ✂️ Scissors)
- **Population Tracking**: Live counters show current entity counts
- **Win/Lose Conditions**: Win by having your type dominate, lose if defeated
- **Menu System**: Choose your weapon at the start
- **Game Over Screen**: Play again or quit options

## Requirements

- Python 3.x
- Pygame library

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/rock-paper-scissors-simulation.git
cd rock-paper-scissors-simulation
```

2. Install dependencies:
```bash
pip install pygame
```

## How to Run

Run the game with:
```bash
python rps_game.py
```

## Controls

- **Menu**: Click on emoji buttons to choose Rock, Paper, or Scissors
- **Gameplay**: Use WASD or arrow keys to move your entity
- **Game Over**: Click "Play Again" to restart or "Quit" to exit

## Game Mechanics

- Your entity is highlighted with a golden circle
- AI entities bounce off screen edges
- Collisions trigger conversions immediately
- Game ends when only one type remains or your entity is converted

## Screenshots

*(Add screenshots here when available)*

## Contributing

Feel free to fork and submit pull requests. Suggestions for improvements are welcome!

## License

This project is open source. Feel free to use and modify as needed.
