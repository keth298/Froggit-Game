"""
Subcontroller module for Froggit

This module contains the subcontroller to manage a single level in the Froggit
game. Instances of Level represent a single game, read from a JSON. Whenever
you load a new level, you are expected to make a new instance of this class.

The subcontroller Level manages the frog and all of the obstacles. However,
those classes are all defined in models.py. The only thing in this class is
the level class, which manages the game objects.

This module should not contain any classes other than Level. If you need a new
class, it should go in the the models.py module.

This module uses two sound files. The victory sound is by freesound_community
and can be found on pixabay.com at the following link:
https://pixabay.com/sound-effects/8-bit-victory-sound-101319/
The death sound is by freesound_community and can be found on pizabay.com at
the following link:
https://pixabay.com/sound-effects/water-splash-80537/

# Ethan Kim ehk79
# 12/10/25
"""
from game2d import *
from consts import *
from models import *

import random

# PRIMARY RULE: Level can only access attributes in models.py using getters
# and setters. Level is NOT allowed to access anything in app.py (Subcontrollers
# are not permitted to access anything in their parent. To see why, take CS 3152)


class Level(object):
    """
    This class controls a single level of Froggit.

    This subcontroller has a reference to the frog and the game terrain. The
    terrain is broken up into individual lanes. Each lane is a list of objects
    from classes defined in models.py. Hence the terrain is essentially a 2d
    list of game objects representing how to display objects to the screen.

    If you want to pause the game, tell this controller to draw, but do not
    update. See subcontrollers.py from lecture for an example. This class will
    be similar to that one in many ways.

    All attributes of this class are to be hidden. No attribute should be
    accessed  without going through a getter/setter first. However, just
    because you have an attribute does not mean that you have to have a getter
    for it. For example, the Froggit app probably never needs to access the
    attribute for the Frog object, so there is no need for a getter.

    The one thing you DO need a getter for is the width and height. The width
    and height of a level is different than the default width and height and
    the window needs to resize to match. That resizing is done in the Froggit
    app, and so it needs to access these values in the level. The height value
    should include one extra grid square to support the number of lives meter.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE
    # Attribute _water: The water tile that makes up the background
    # Invariant: _water is a GTile
    #
    # Attribute _width: The width of the level in grid squares
    # Invariant: _width is an int >= 1
    #
    # Attribute _height: The height of the level in grid squares (not including
    #                   the life bar)
    # Invariant: _height is an int >= 1
    #
    # Attribute _frog: The frog (the player)
    # Invariant: _frog is a Frog object
    #
    # Attribute _lanes: The list of terrain objects in the level
    # Invariant: _lanes is a 2-dimensional list of Pad, Hedge, or Exit objects
    #
    # Attribute _lives: The list of images representing the amount of lives
    # Invariant: _lives is a list of 0 to FROG_LIVES GImage objects
    #
    # Attribute _lives_label: The label for the amount of lives
    # Invariant: _lives_label is a GLabel
    #
    # Attribute _frog_start_x: The grid x-coordinate of the frog start
    # Invariant: _frog_start_x is an int >= 0
    #
    # Attribute _frog_start_y: The grid y-coordinate of the frog start
    # Invariant: _frog_start_y is an int >= 0
    #
    # Attribute _currents: The current speed for each terrain lane
    # Invariant: _currents is a list of numbers with length equal to len(_lanes)
    #
    # Attribute _nextwave: The name of the JSON file of the next level
    # Invariant: _nextwave is a nonempty string or None
    #
    # Attribute _score_label: The label for the user's score
    # Invariant: _score_label is a GLabel
    #
    # Attribute _score: The actual time in seconds
    # Invariant: _score is a GLabel
    #
    # Attribute _fly: The fly in this Level
    # Invariant: _fly is a Fly object or None
    #
    # Attribute _time_reduction: The amount of time reduced for catching a fly
    # Invariant: _time_reduction is a float >= 0
    #
    # Attribute _sound_on: Whether sounds are currently enabled
    # Invariant: _sound_on is a bool
    #
    # Attribute _jump_sound: The sound for when the frog jumps
    # Invariant: _jump_sound is a Sound object
    #
    # Attribute _death_sound: The sound for when the frog dies
    # Invariant: _death_sound is a Sound object
    #
    # Attribute _victory_sound: The sound for when an exit is occupied
    # Invariant: _victory_sound is a Sound object
    #
    # Attribute _buzz_sound: The sound for when the fly buzzes
    # Invariant: _buzz_sound is a Sound object
    #
    # Attribute _splat_sound: The sound for when the fly is caught
    # Invariant: _splat_sound is a Sound object
    #
    # Attribute _buzz_timer: The amount of time since the last fly buzz
    # Invariant: _buzz_timer is a float >= 0

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    def getWidth(self):
        """
        Returns the level width in grid squares.
        """
        return self._width

    def getHeight(self):
        """
        Returns the level height in grid squares (including the life bar).
        """
        return self._height

    def getLives(self):
        """
        Returns the number of lives the user has left on the level
        """
        return len(self._lives)

    def getNextwave(self):
        """
        Returns the name of the JSON file of the next level or None
        """
        return self._nextwave

    def getTimeReduction(self):
        """
        Returns the current amount of time reduction
        """
        time_reduction = self._time_reduction
        self._time_reduction = 0.0
        return time_reduction

    def setScore(self,value):
        """
        Sets the score label to display a given score

        Parameter value: The  amount of time spent on the level(s) in seconds
        Precondition: value is a num >= 0
        """
        msg = 'value must be a num'
        assert isinstance(value,int) or isinstance(value,float), msg
        assert value >= 0, 'value must be >= 0'
        score = str(round(value,2))
        index = score.find('.')
        if len(score[index+1:]) == 1:
            score += '0'
        self._score.text = str(score)

    def setSoundon(self, value):
        """
        Sets the sound on or off

        Parameter value: The value to set the sound on or off
        Preconditon: value is a bool
        """
        assert isinstance(value,bool), 'value must be a bool'
        self._sound_on = value
        if value:
            volume = 1.0
        else:
            volume = 0.0
        self._jump_sound.volume = volume
        self._death_sound.volume = volume
        self._victory_sound.volume = volume
        self._buzz_sound.volume = volume
        self._splat_sound.volume = volume

    # INITIALIZER (standard form) TO CREATE THE FROG AND LANES
    def __init__(self, data, lives=FROG_LIVES):
        """
        Initializes a Level of Froggit

        Parameter data: The description of the level
        Precondition: data is a dictionary

        Parameter lives: The number of lives the frog starts with on this Level
        Preconditon: lives is an int >= 0
        """
        assert isinstance(data,dict), 'data is not a dict'
        assert isinstance(lives,int) and lives >= 0, 'lives must be an int >= 0'

        self._water_background_helper(data)
        self._frog_helper(data)
        self._lanes_helper(data)
        self._currents_helper(data)
        self._lives_helper(lives)
        self._score_helper()
        self._fly_helper()

        frog_start = data['start']
        self._frog_start_x = frog_start[0]
        self._frog_start_y = frog_start[1]
        try:
            self._nextwave = data['nextwave']
        except:
            self._nextwave = None

        self._sound_helper()

    # UPDATE METHOD TO MOVE THE FROG AND UPDATE ALL OF THE LANES
    def update(self, input, dt):
        """
        Updates the frog for this level

        This method checks if the frog is grounded. If it is grounded, it then
        checks if any WASD key is being pressed and computes the corresponding
        jump location for the frog in pixels. It then turns the frog to face
        the direction of the jump and calls the frog's start_jump method. If
        the frog is not grounded, the method ignores any keyboard input and
        instead calls the frog's move_frog method, moving the frog's jump by
        dt seconds. Additionally, this method returns the frog_state, i.e.
        either dead, exited, or None. If the frog has reached an unoccupied
        exit, it has exited; if the frog has died, it is dead; and if nothing
        happens, it is None.

        Parameter input: The keyboard input
        Precondition: input is a GInput

        Parameter dt: The number of seconds that have passed since the last
        animation frame.
        preconditon: dt is an int or float and dt >= 0
        """
        assert isinstance(dt,int) or isinstance(dt,float), 'dt must be a num'
        assert dt >= 0, 'dt must be positive'

        self._fly_buzz_helper(dt)

        if self._frog is None:
            return None

        if self._frog.getGrounded():
            direction = self._direction_helper(input)
            if direction is not None:
                self._frog.angle = direction
                self._move_helper(direction)
        else:
            self._frog.move_frog(dt)

        self._currents_update_helper(dt)
        self._fly_capture_helper()

        if self._exit_checker_helper():
            return 'exited'
        elif self._is_frog_dead_helper():
            return 'dead'
        else:
            return None

    # DRAW METHOD TO DRAW THE FROG AND THE INDVIDUAL LANES
    def draw(self,view):
        """
        Draws the level

        Parameter view: The game view
        Precondition: view is a GView
        """
        self._water.draw(view)

        for lane in self._lanes:
            for object in lane:
                object.draw(view)

        for life in self._lives:
            life.draw(view)

        self._lives_label.draw(view)
        self._score_label.draw(view)
        self._score.draw(view)
        if self._frog is not None:
            self._frog.draw(view)

    # ANY NECESSARY HELPERS (SHOULD BE HIDDEN)
    def _water_background_helper(self,data):
        """
        Initializes the water background for this level

        Parameter data: The description of the level
        Precondition: data is a dictionary
        """
        size = data['size']
        grid_width = size[0]
        grid_height = size[1]

        self._width = grid_width
        self._height = grid_height + 1

        water_width = grid_width * GRID_SIZE
        water_height = grid_height * GRID_SIZE

        self._water = GTile(x=water_width/2,y=water_height/2,
            width=water_width,
            height=water_height,
            source=WATER_IMAGE
        )

    def _frog_helper(self,data):
        """
        Initializes the Frog for this level

        Parameter data: The description of the level
        Precondition: data is a dictionary
        """
        start = data['start']
        x = start[0]
        y = start[1]

        self._frog = Frog(x,y)

    def _lanes_helper(self,data):
        """
        Initializes the terrain lanes for this Level

        Parameter data: The description of the level
        Precondition: data is a dictionary
        """
        lanes = data['lanes']
        self._lanes = []

        for i in range(len(lanes)):
            lane = lanes[i]
            lane_acc = []
            for object in lane:
                type = object['type']
                source = object['image']
                col = object['column']

                if type == 'pad':
                    terrain = Pad(i,col,source)
                elif type == 'hedge':
                    terrain = Hedge(i,col,source)
                elif type == 'exit':
                    terrain = Exit(i,col,source)

                lane_acc.append(terrain)
            self._lanes.append(lane_acc)

    def _lives_helper(self, lives):
        """
        Initializes the lives bar for this Level

        Parameter lives: The number of lives to display
        Precondtion: lives is an int >= 0
        """
        y = (self._height - 0.5) * GRID_SIZE
        initial_x = (self._width - 2.5) * GRID_SIZE

        self._lives = []
        for i in range(lives):
            life = GImage(x=initial_x + i * GRID_SIZE, y=y,
                width=GRID_SIZE,
                height=GRID_SIZE,
                source=FROG_HEAD
            )
            self._lives.append(life)

        self._lives_label = GLabel(text='LIVES:',font_size=ALLOY_SMALL,
            font_name=ALLOY_FONT,
            linecolor=[0.0,0.45,0.04,1.0],
            right=self._lives[0].left,
            y=y
        )

    def _score_helper(self):
        """
        Initializes the score label for this level
        """
        self._score_label = GLabel(text='Time: ',font_size=ALLOY_SMALL,
            font_name=ALLOY_FONT,
            linecolor=[0.0,0.45,0.04,1.0],
            left=0,
            y=(self._height - 0.5) * GRID_SIZE
        )
        self._score = GLabel(text='0.00',font_size=ALLOY_SMALL,
            font_name='heuristica.ttf',
            linecolor=[0.0,0.45,0.04,1.0],
            left=2.3*GRID_SIZE,
            y=(self._height - 0.5) * GRID_SIZE
        )

    def _fly_helper(self):
        """
        Initializes the fly for this level

        The fly if randomly placed on one Pad in the level. If there are no
        pads in the level, no fly is created.
        """
        self._fly = None
        self._buzz_timer = 0.0
        self._time_reduction = 0.0

        pads = []
        i = 0
        while i < len(self._lanes):
            lane = self._lanes[i]
            for obj in lane:
                if isinstance(obj,Pad):
                    pads.append((i,obj))
            i += 1

        if len(pads) == 0:
            self._fly = None
            return

        index = random.randint(0,len(pads) - 1)
        lane_index = pads[index][0]
        pad = pads[index][1]

        col = int((pad.x - GRID_SIZE/2) // GRID_SIZE)
        self._fly = Fly(lane_index,col,FLY_IMAGE)
        self._lanes[lane_index].append(self._fly)

    def _sound_helper(self):
        """
        Initializes all of the sound attributes for this level
        """
        self._sound_on = True
        self._jump_sound = Sound('croak.wav')
        self._death_sound = Sound('splash.mp3')
        self._victory_sound = Sound('victory.mp3')
        self._buzz_sound = Sound('buzz.wav')
        self._splat_sound = Sound('splat.wav')

    def _currents_helper(self,data):
        """
        Initializes the currents for this level.

        Parameter data: The description of the level
        Precondition: data is a dictionary
        """
        currents = data['currents']
        assert isinstance(currents,list), 'currents must be a list'
        msg = 'the length of currents must be equal to the length of _lanes'
        assert len(currents) == len(self._lanes), msg
        msg = 'every current must be a number'
        for current in currents:
            assert isinstance(current,int) or isinstance(current,float), msg
        self._currents = currents

    def _direction_helper(self,input):
        """
        Returns the requested direction that the frog will face before jumping

        This method checks the WASD keys and returns the directions that the
        frog must face before jumping.

        Parameter input: The keyboard input
        Precondition: input is a GInput
        """
        if input.is_key_pressed('w') or input.is_key_pressed('W'):
            return FROG_NORTH
        if input.is_key_pressed('a') or input.is_key_pressed('A'):
            return FROG_WEST
        if input.is_key_pressed('s') or input.is_key_pressed('S'):
            return FROG_SOUTH
        if input.is_key_pressed('d') or input.is_key_pressed('D'):
            return FROG_EAST
        return None

    def _move_helper(self,direction):
        """
        Starts a frog jump in the given direction

        This method computes the landing location in pixels of the jump and
        uses the _restrict_frog_helper method to move the frog to the landing
        location if the landing location is oncreen and not a hedge.

        Paramter direction: The direction for the jump
        Precondition: direction is one of FROG_NORTH, FROG_SOUTH, FROG_EAST,
        or FROG_WEST.
        """
        msg = 'direction must be a valid frog orientation'
        assert direction in (FROG_NORTH, FROG_SOUTH, FROG_EAST, FROG_WEST), msg

        if direction == FROG_NORTH:
            x = self._frog.x
            y = self._frog.y + GRID_SIZE
        elif direction == FROG_WEST:
            x = self._frog.x - GRID_SIZE
            y = self._frog.y
        elif direction == FROG_SOUTH:
            x = self._frog.x
            y = self._frog.y - GRID_SIZE
        elif direction == FROG_EAST:
            x = self._frog.x + GRID_SIZE
            y = self._frog.y

        self._restrict_frog_helper(x,y)

    def _restrict_frog_helper(self,x,y):
        """
        Restricts the movement of the frog

        This method checks whether the pixel landing position (x,y) is
        onscreen and not in a hedge. Onscreen is defined as the part of the
        window that includes the water tiles. If either restriction fails,
        the frog does not move. Otherwise, it calls the frog's start_jump
        method to begin the jumptoward (x,y).

        Parameter x: The x-coordinate of the landing location
        Precondition: x is an int or a float

        Parameter y: The y-coordinate of the landing location
        Precondition: y is an int or a float
        """
        assert isinstance(x,int) or isinstance(x,float), 'x must be a number'
        assert isinstance(y,int) or isinstance(y,float), 'y must be a number'

        col = int(x // GRID_SIZE)
        row = int(y // GRID_SIZE)
        lane = self._lanes[row]

        left = x - FROG_RADIUS
        right = x + FROG_RADIUS

        in_bounds = (0 <= col <= self._width) and (0 <= row <= self._height - 1)
        hedge = False
        for obj in lane:
            contain = obj.contains((left,y)) or obj.contains((right,y))
            if isinstance(obj,Hedge) and contain:
                hedge = True
            elif isinstance(obj,Exit) and contain:
                if obj.getOccupied():
                    hedge = True

        if in_bounds and not hedge:
            self._frog.start_jump(x,y)
            if self._sound_on:
                self._jump_sound.play()

    def _is_frog_dead_helper(self):
        """
        Returns whether or not the frog is dead or not

        The frog is labeled as dead if the frog is not in the air and the frog
        is not a Pad or an Exit object containing the frog position. This
        funciton returns true if the frog is dead and false otherwise.
        """
        if self._frog is None:
            return True

        frog_in_air = not self._frog.getGrounded()

        x = self._frog.x
        y = self._frog.y
        left = x - FROG_RADIUS
        right = x + FROG_RADIUS

        in_bounds = left >= 0 and right <= self._width * GRID_SIZE

        row = int(y // GRID_SIZE)
        lane = self._lanes[row]

        on_pad_or_exit_left = False
        on_pad_or_exit_right = False
        for obj in lane:
            if isinstance(obj,Pad) or isinstance(obj,Exit):
                if obj.contains((left,y)):
                    on_pad_or_exit_left = True
                if obj.contains((right,y)):
                    on_pad_or_exit_right = True
        on_pad_or_exit = on_pad_or_exit_left and on_pad_or_exit_right
        return (not frog_in_air and not on_pad_or_exit) or not in_bounds

    def _currents_update_helper(self,dt):
        """
        Updates the lanes according to their currents and dt

        This method moves every terrain object in each lane by their current
        multiplied by dt. If the current is positive, the objects in the lane
        will move right and if negative, the objects will move left.
        Additionally, the method will wrap the object back around to its
        corresponding side after the object has completely dissapeared
        offscreen. Finally, if the frog is grounded and on a moving pad/exit,
        the method drags the frog along with it.

        Parameter dt: The number of seconds that have passed since the last
        animation frame.
        preconditon: dt is an int or float and dt >= 0
        """
        for i in range(len(self._lanes)):
            current = self._currents[i]
            dx = current * dt

            for obj in self._lanes[i]:
                obj.x += dx
                if dx > 0:
                    if obj.left >= self._width * GRID_SIZE:
                        obj.x -= (self._width + 1) * GRID_SIZE
                elif dx < 0:
                    if obj.right <= 0:
                        obj.x += (self._width + 1) * GRID_SIZE

            y = int(self._frog.y // GRID_SIZE)
            if not self._is_frog_dead_helper() and y == i:
                self._frog.x += dx

    def _fly_buzz_helper(self,dt):
        """
        Plays the buzzing sound for the fly every FLY_BUZZ_INTERVAL seconds

        Parameter dt: The number of seconds that have passed since the last
        animation frame.
        preconditon: dt is an int or float and dt >= 0
        """
        if not self._fly is None:
            self._buzz_timer += dt
            if self._buzz_timer >= FLY_BUZZ_INTERVAL:
                self._buzz_timer = 0.0
                if self._sound_on:
                    self._buzz_sound.play()

    def _fly_capture_helper(self):
        """
        Checks whether the frog has captured the fly and gives time reduction

        When the fly is captured, the fly is removed and a time reduction of
        TIME_REDUCTION seconds is awarded.
        """
        if not self._frog is None and not self._fly is None:
            x = self._frog.x
            y = self._frog.y
            if self._fly.contains((x,y)):
                row = int(self._fly.y // GRID_SIZE)
                try:
                    self._lanes[row].remove(self._fly)
                except ValueError:
                    pass
                self._fly = None
                self._buzz_timer = 0.0
                self._time_reduction += TIME_REDUCTION

                if self._sound_on:
                    self._splat_sound.play()

    def kill_frog(self):
        """
        Removes the frog from the level (sets it as None)
        """
        if self._sound_on:
            self._death_sound.play()
        self._frog = None
        if len(self._lives) > 0:
            self._lives.pop()

    def reset_frog(self):
        """
        Resets the frog at the frog starting position
        """
        self._frog = Frog(self._frog_start_x,self._frog_start_y)

    def lives_checker(self):
        """
        Returns if there are any lives left for the Frog
        """
        return len(self._lives) > 0

    def _exit_checker_helper(self):
        """
        Returns whether an exit was occupied

        If the grounded frog is in an unoccupied Exit, this method marks the
        Exit as occupied, removes the frog from the level and returns True.
        Otherwise, the method returns False.
        """
        frog_grounded = self._frog is not None and self._frog.getGrounded()
        if not frog_grounded:
            return False

        x = self._frog.x
        y = self._frog.y
        left = x - FROG_RADIUS
        right = x + FROG_RADIUS

        row = int(y // GRID_SIZE)
        lane = self._lanes[row]

        for obj in lane:
            contain = obj.contains((left,y)) and obj.contains((right,y))
            if isinstance(obj,Exit) and contain:
                if not obj.getOccupied():
                    obj.setOccupied(True)
                    self._frog = None
                    if self._sound_on:
                        self._victory_sound.play()
                    return True

        return False

    def all_exits_occupied(self):
        """
        Returns whether every exit in the level is occupied
        """
        checker = True
        for lane in self._lanes:
            for obj in lane:
                if isinstance(obj,Exit):
                    checker = checker and obj.getOccupied()
        return checker
