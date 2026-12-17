1. GAME CONCEPT

This is a car dodging game built using Python and Pygame. 
You control a car on a road while trying to avoid enemy cars 
that appear randomly and move downward. 

Each time you dodge an enemy car that goes off-screen, you earn 1 point.
If you crash into an enemy car, you lose 1 life. The game ends when 
you have no lives left (start with 3 lives).

The objective: survive as long as you can, get the highest score, and 
dodge all enemy cars without crashing.


2. FEATURES

- Start Screen: Press SPACE to begin the game
- Score System: +1 point for each enemy car that passes
- High Score: Tracks the best score during the session
- Lives System: Start with 3 lives, lose 1 on collision, game ends at 0
- Increasing Difficulty: Enemy speed increases every 10 points
- Game Over Screen: Shows final score, high score, and restart options
- FPS Limit: Game runs at 60 FPS for smooth gameplay


3. HOW TO RUN THE GAME

Requirements:
- Python 3
- Pygame installed

To install Pygame:
    python3 -m pip install pygame

OR (Windows):
    python -m pip install pygame

Files needed (all in the same folder):
- car.png                                              → Player's car image
- otherCar.png                                         → Enemy car image
- Pygame project submission [Mohamed Amine Ben Ameur].py  → Main game file

To run the game (choose one):
    python3 "Pygame project submission [Mohamed Amine Ben Ameur].py"
    
OR in Windows:
    python "Pygame project submission [Mohamed Amine Ben Ameur].py"


4. CONTROLS

- Press A or LEFT arrow   → Move player car to left lane
- Press D or RIGHT arrow  → Move player car to right lane
- Press SPACE             → Start the game (on start screen)
- Press R                 → Restart the game (on game over screen)
- Press ESC               → Quit the game (on game over screen)


5. GAME CLASSES (5 Total)

1. PlayerCar:
   Manages the player's car position, image, and movement.
   - Loads car image and rotates it
   - Tracks current lane (left or right)
   - move_left() and move_right() methods to change lanes
   - draw() method to display car on screen

2. EnemyCar:
   Manages the enemy car movement and positioning.
   - Loads enemy car image
   - Spawns randomly in left or right lane at top of screen
   - move() method moves car downward each frame
   - Returns True when car goes off-screen (used for scoring)
   - Speed increases during gameplay

3. Road:
   Handles drawing the road and lane markings.
   - Draws green grass background
   - Draws gray road surface
   - Draws white lane dividing lines and road boundaries

4. ScoreBoard:
   Manages all game statistics and UI display.
   - Tracks score, high_score, and lives
   - increase_score() adds 1 point and updates high score
   - decrease_lives() removes 1 life when collision happens
   - increase_enemy_speed() increases enemy speed every 10 points
   - draw() displays score, high score, and lives on screen

5. Game:
   Main game controller that runs everything.
   - Initializes all objects (player, enemy, scoreboard, road)
   - start_screen() displays title and "Press SPACE to Start"
   - handle_events() processes player input (A/D or arrow keys)
   - check_collision() detects if player and enemy cars collide
   - game_over() displays final score and restart options
   - run() main game loop that updates everything 60 times per second


6. GAME MECHANICS EXPLAINED

COLLISION DETECTION:
- Cars are in the same lane if their X positions are within 60 pixels
- Collision happens if cars are close vertically (within 150 pixels)
- When collision occurs: lose 1 life, enemy resets position

SCORING:
- +1 point for each enemy car that goes completely off-screen
- High score tracks the best score achieved this session

DIFFICULTY:
- Enemy starts at speed 3
- Every 10 points, enemy speed increases by 2
- Gets progressively harder as you survive longer

LANES:
- Left lane: 30% from left edge of road
- Right lane: 70% from left edge of road
- Car snaps to center of selected lane


7. EXAMPLE GAMEPLAY

Start → Press SPACE → 
Dodge enemy cars (move left/right with A/D keys) → 
Each dodged car = +1 score → 
Avoid collisions → 
At 10 points, enemies get faster → 
If hit 3 times, game over → 
Press R to restart


Created by: Mohamed Amine Ben Ameur
Date: 2025