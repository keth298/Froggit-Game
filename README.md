# Froggit - Directions and Extensions
# Ethan Kim

==================================================

HOW TO RUN THE GAME

1. Open Terminal.
2. Navigate to the Froggit folder:
cd path/to/Froggit
3. Run the game using:
python froggit <level-name>

Example:
python froggit easyv2

The level name corresponds to a JSON file in the Data folder (without the .json extension).

==================================================

OBJECTIVE / HOW TO WIN

The objective is to guide the frog safely across the map and occupy all exit pads in a level without running out of lives.

- Each occupied exit remains permanently filled.
- Once all exits are filled:
  - If a next level exists, press C to continue.
  - If no next level exists, the player wins the game.
- Losing all lives results in a game over.

==================================================

KEYBOARD CONTROLS

Movement (WASD):
W – move up (north)
A – move left (west)
S – move down (south)
D – move right (east)

Other controls:
S – start the game from the title screen
C – continue after a life loss or advance to the next level
R – restart after a win or loss
O – toggle sound on and off

==================================================

MULTIPLE LEVELS

When all exits in a level are occupied, the game checks for a nextwave.

- If a nextwave exists, the player must press C to continue.
- Lives and player score carry between levels.
- If no nextwave exists, the player wins.

If the player wins or loses and presses R to restart, the game resets to the original level that the player started at, not the level where the player died.

Level progression:
easyv2.json goes to hedgesv2.json
hedgesv2.json goes to mediumv2.json
mediumv2.json goes to largev2.json
largev2.json goes to offsetv2.json
offsetv2.json goes to steady-currentv2.json
steady-currentv2.json goes to variable-currentv2.json
variable-currentv2.json goes to None (player wins)

malformedv2.json does not transition.

Modified levels can be accessed the same way as regular levels:
python froggit mediumv2
python froggit largev2

==================================================

PLAYER SCORE SYSTEM

The player’s score is the total time spent across all levels.

- The timer pauses during deaths and level transitions.
- Score is tracked across every level.
- Score never drops below zero.

==================================================

SOUND EFFECTS

Sound effects include:

- Frog sound on every movement
- Splash sound on every death
- Victory sound when an exit is occupied
- Fly buzzing sound every 5 seconds while active
- Fly splat sound when the fly is caught

Sound can be toggled at any time by pressing O.
A sound icon is displayed to the left of the lives bar and switches when sound is toggled.

Sound credits:
Sound on icon: https://www.flaticon.com/free-icons/volume
Sound off icon: https://www.flaticon.com/free-icons/mute
Splash sound: https://pixabay.com/sound-effects/water-splash-80537/
Victory sound: https://pixabay.com/sound-effects/8-bit-victory-sound-101319/

==================================================

FROG ANIMATION

The frog uses a GSprite with frog2.png containing 5 animation frames.

- When grounded, the first frame is displayed.
- During a jump, frames advance based on jump progress.
- After landing, the sprite resets to the first frame.

==================================================

FLY BONUS

- One fly spawns once per level.
- The fly is randomly placed on a pad at the start of the level.
- If there are no pads, no fly is spawned.
- While active, a buzzing sound plays every 5 seconds.
- When the frog lands on the fly:
  - A splat sound is played.
  - The player’s score is reduced by 5 seconds.
  - The score never drops below zero.

==================================================
