# Asteroids Game

A classic arcade-style Asteroids game built with Python and Pygame. Control a spaceship to destroy incoming asteroids and survive as long as possible.

## Features

- **Player-controlled spaceship** with rotation and movement controls
- **Asteroids** of varying sizes that spawn randomly and split into smaller pieces when destroyed
- **Shooting mechanics** with cooldown system to fire projectiles
- **Collision detection** for asteroid-player and shot-asteroid interactions
- **Sprite-based rendering** for smooth animation and gameplay
- **Event logging** for game state tracking

## Requirements

- Python 3.12+
- Pygame 2.6.1

## Installation

1. Clone or download this repository
2. Install dependencies using `uv`:

```bash
uv sync
```

Or install manually:

```bash
pip install pygame==2.6.1
```

## Running the Game

Start the game with:

```bash
uv run main.py
```

Or run directly with Python:

```bash
python main.py
```

## Controls

- **A** - Rotate left
- **D** - Rotate right
- **W** - Move forward
- **S** - Move backward
- **Space** - Fire (shoot at asteroids)
- **ESC** or close window - Quit game

## Game Rules

- Destroy asteroids by shooting them
- Large asteroids split into medium asteroids when destroyed
- Medium asteroids split into small asteroids when destroyed
- Small asteroids are destroyed completely
- Avoid colliding with asteroids or you lose
- The game continues indefinitely with asteroids constantly spawning

## Project Structure

```
asteroids_game/
├── main.py              # Main game loop and initialization
├── player.py            # Player spaceship class
├── asteroids.py         # Asteroid class
├── asteroidfield.py     # Asteroid spawning system
├── shot.py              # Projectile class
├── circleshape.py       # Base sprite class for circular objects
├── constants.py         # Game configuration constants
├── logger.py            # Event and state logging
├── pyproject.toml       # Project configuration
└── README.md            # This file
```

## Game Settings

All game constants are configured in [constants.py](constants.py):

- **SCREEN_WIDTH**: 1280 pixels
- **SCREEN_HEIGHT**: 720 pixels
- **PLAYER_RADIUS**: 20 pixels
- **PLAYER_TURN_SPEED**: 300 degrees/second
- **PLAYER_SPEED**: 200 pixels/second
- **ASTEROID_MIN_RADIUS**: 20 pixels
- **ASTEROID_SPAWN_RATE**: 0.8 seconds between spawns

## Architecture

The game uses a component-based architecture with:

- **Sprite Groups** for managing drawable and updatable objects
- **Collision Detection** via sprite overlap checking
- **Cooldown System** for player shooting mechanics
- **Event Logging** for game tracking and debugging

## License

This is an educational project based on classic arcade game mechanics.
