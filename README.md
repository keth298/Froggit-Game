# Froggit - Directions and Extensions
# Ethan Kim ehk79
# 12/10/25

1. Keyboard Controls:
Basic movement follows WASD keys.
W: move up (north)
A: move left (west)
S: move down (south)
D: move right (east)

Other controls are standard. S starts the game from the title screen,
C continues after a life loss or there is an advance to the next level,
R restarts the game after a win or loss. Additionally, O toggles the sound
on and off.

2. Multiple Levels
When all exits in a level are occupied, the game checks if there is a nextwave
and if there is a nextwave, the player must press C to continue onto the next
level. Lives and player score carries between levels. If there is not a
nextwave, the player wins and the win message is shown. If the player wins or
loses and presses R to restart, the level is reset to the original level that
the player started at, not the level that the player died at.
The level progression is as follows:

easyv2.json goes to hesgesv2.json,
hedgesv2.json goes to mediumv2.json,
mediumv2.json goes to largev2.json,
largev2.json goes to offsetv2.json,
offsetv2.json goes to steady-currentv2.json,
steady-currentv2.json goes to variable-currentv2.json,
variable-currentv2.json goes to None (The Player Wins)
malformedv2.json does not transition either

The modified levels can be accessed in the same way that regular levels are
accessed, i.e. writing 'python froggit easyv2' or 'python froggit largev2' in
the terminal.

3. Player Score System
The player's score is the total time spent across all levels. When the game is
paused, i.e. a death or switching between levels, the timer is also paused.
The player score is tracked across every level they play through.

4. Sound effects
There is a frog sound effect for every time the player moves, a splash sound
effect every death, a victory sound every time an exit is occupied, a fly
buzzing sound effect every 5.0 seconds (when the fly exists), and a fly splat
sound effect for when the fly is caught by the player. Sound can be toggled on
or off by pressing O at any time. A sound icon is displayed to the left of the
levels bar which switches when sound is on and off. The following links are
the sources of the sound icons, splash sound, and victory sound.

sound on icon:
<a href="https://www.flaticon.com/free-icons/volume" title="volume icons">
Volume icons created by Cuputo - Flaticon</a>

sound off icon:
<a href="https://www.flaticon.com/free-icons/mute" title="mute icons">
Mute icons created by Pixel perfect - Flaticon</a>

splash sound:
https://pixabay.com/sound-effects/water-splash-80537/

victory sound:
https://pixabay.com/sound-effects/8-bit-victory-sound-101319/

5. Frog Animation
The frog jumping animation is now a GSprite using frog2.png with 5 animation
frames. When grounded, the frog displays the first frame. During the jump,
the frame advances based on how far along the jump is. When the jump is
complete, the sprite returns to the first frame.

6. Fly Bonus
A fly spawns once per level. The fly is randomly placed on a pad at the start
of the level. If there are no pads, there is no fly. While the fly is active,
a buzzing sound plays every 5 seconds. Additionally, when the frog lands on
the fly, a splat sound is played and the player's score is reduced by 5
seconds. However, the score never drops below zero.
