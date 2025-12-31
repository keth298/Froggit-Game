"""
Primary module for Froggit

This module contains the main controller class for the Froggit application.
There is no need for any additional classes in this module. If you need more
classes, 99% of the time they belong in either the level module or the models
module. If you are unsure about where a new class should go, post a question on
Ed Discussions.

This module uses two images to represent whether the sound is toggled or not.
Per Flaticon license, these images were made by Cuputo and Pixel perfect on
Flaticon.com and can be found at the following links:
<a href="https://www.flaticon.com/free-icons/volume" title="volume icons">
Volume icons created by Cuputo - Flaticon</a>
<a href="https://www.flaticon.com/free-icons/mute" title="mute icons">
Mute icons created by Pixel perfect - Flaticon</a>

# Ethan Kim ehk79
# 12/10/25
"""
from consts import *
from game2d import *
from level  import *
import introcs

from kivy.logger import Logger


# PRIMARY RULE: Froggit can only access attributes in level.py via getters/setters
# Froggit is NOT allowed to access anything in models.py.


class Froggit(GameApp):
    """
    The primary controller class for the Froggit application

    This class extends GameApp and implements the various methods necessary for
    processing the player inputs and starting/running a game.

        Method start begins the application.

        Method update either changes the state or updates the Level object

        Method draw displays the Level object and any other elements on screen

    Because of some of the weird ways that Kivy works, you SHOULD NOT create an
    initializer __init__ for this class. Any initialization should be done in
    the start method instead. This is only for this class. All other classes
    behave normally.

    Most of the work handling the game is actually provided in the class Level.
    Level should be modeled after subcontrollers.py from lecture, and will have
    its own update and draw method.

    The primary purpose of this class is managing the game state: when is the
    game started, paused, completed, etc. It keeps track of that in a hidden
    attribute

    Attribute view: The game view, used in drawing (see examples from class)
    Invariant: view is an instance of GView and is inherited from GameApp

    Attribute input: The user input, used to control the ship and change state
    Invariant: input is an instance of GInput and is inherited from GameApp
    """
    # HIDDEN ATTRIBUTES
    # Attribute _state: The current state of the game (taken from const.py)
    # Invariant: _state is one of STATE_INACTIVE, STATE_NEWWAVE, STATE_PAUSED,
    #            STATE_ACTIVE, STATE_CONTINUE
    #
    # Attribute _level: The subcontroller for a level, managing the game
    # Invariant: _level is a Level object or None if there is no level is
    #            currently active
    #
    # Attribute _title: The title of the game
    # Invariant: _title is a GLabel, or None if there is no title to display
    #
    # Attribute _text: A message to display to the player
    # Invariant: _text is a GLabel, or None if there is no message to display

    # LIST MORE ATTRIBUTES (AND THEIR INVARIANTS) HERE IF NECESSARY
    # Attribute _pause_bar: Background ractangle for when game is paused
    # Invariant: _pause_bar is a GRectangle or None
    #
    # Attribute _level_name: The JSON file name of the current level
    # Invariant: _level_name is a nonempty string or None
    #
    # Attribute _lives_left: The number of lives left to give to the next Level
    # Invariant: _lives_left is an int >= 0
    #
    # Attribute _pause_mode: Why the game is currently paused
    # Invariant: _pause_mode is either 'life_lost', 'next_level', or None
    #
    # Attribute _score: The amount of time spent on the level(s) in seconds
    # Invariant: _score is a float >= 0
    #
    # Attribute _sound_on: Whether sound is on or off
    # Invariant: _sound_on is a bool
    #
    # Attribute _sound_icon: Clickable label to toggle sound
    # Invariant: _sound_icon is a GImage

    # DO NOT MAKE A NEW INITIALIZER!

    # THREE MAIN GAMEAPP METHODS
    def start(self):
        """
        Initializes the application.

        This method is distinct from the built-in initializer __init__ (which
        you should not override or change). This method is called once the
        game is running. You should use it to initialize any game specific
        attributes.

        This method should make sure that all of the attributes satisfy the
        given invariants. When done, it sets the state to STATE_INACTIVE and
        creates both the title and a message saying that the user should press
        a key to play a game.
        """
        # IMPLEMENT ME
        self._title = GLabel(text='FROGGIT',
            font_size=ALLOY_LARGE,
            font_name=ALLOY_FONT,
            linecolor=[0.0,0.45,0.04,1.0],
            x=self.width/2,
            bottom=self.height/2
        )

        self._text = GLabel(text="Press 's' to Start",
            font_size=ALLOY_MEDIUM,
            font_name=ALLOY_FONT,
            x=self.width/2,
            top=self.height/2
        )

        self._state = STATE_INACTIVE
        self._level = None
        self._pause_bar = None
        self._level_name = DEFAULT_LEVEL
        self._lives_left = FROG_LIVES
        self._pause_mode = None
        self._score = 0.0
        self._sound_on = True
        self._sound_icon = None

    def update(self,dt):
        """
        It is the method that does most of the work. It is NOT in charge of
        playing the game. That is the purpose of the class Level. The primary
        purpose of this game is to determine the current state, and -- if the
        game is active -- pass the input to the Level object to play the game.

        As part of the assignment, you are allowed to add your own states.
        However, at a minimum you must support the following states:
        STATE_INACTIVE, STATE_LOADING, STATE_ACTIVE, STATE_PAUSED,
        STATE_CONTINUE, and STATE_COMPLETE. Each one of these does its own
        thing and might even needs its own helper. We describe these below.

        STATE_INACTIVE: This is the state when the application first opens.
        It is a paused state, waiting for the player to start the game. It
        displays the title and a simple message on the screen. The application
        remains in this state so long as the player never presses a key.

        STATE_LOADING: This is the state that creates a new level and shows it
        on the screen. The application switches to this state if the state was
        STATE_INACTIVE in the previous frame, and the player pressed a key.
        This state only lasts one animation frame (the amount of time to load
        the data from the file) before switching to STATE_ACTIVE. One of the
        key things about this level is that it resizes the window to match the
        level file.

        STATE_ACTIVE: This is a session of normal gameplay. The player can
        move the frog towards the exit, and the game will move all terrain
        (lilypads, logs, hedges, etc...) relative to the current. All of this
        should be handled inside of class Level (NOT in this class). Hence the
        Level class should have  an update() method, just like the subcontroller
        example in lecture.

        STATE_PAUSED: Like STATE_INACTIVE, this is a paused state. However,
        the game is still visible on the screen.

        STATE_CONTINUE: This state restores the frog after it was either killed
        or reached safety. The application switches to this state if the state
        was STATE_PAUSED in the previous frame, and the player pressed a key.
        This state only lasts one animation frame before switching to
        STATE_ACTIVE.

        STATE_COMPLETE: The level is over (all lives are lost or all frogs are
        safe), and is either won or lost.

        You are allowed to add more states if you wish. Should you do so, you
        should describe them here.

        Parameter dt: The time in seconds since last update
        Precondition: dt is a number (int or float)
        """
        # IMPLEMENT ME
        assert isinstance(dt,int) or isinstance(dt,float), 'dt is not a number'

        self._toggle_sound_helper()

        if self._state == STATE_INACTIVE:
            self._inactive_helper()
        elif self._state == STATE_LOADING:
            self._loading_helper()
        elif self._state == STATE_ACTIVE:
            self._active_helper(dt)
        elif self._state == STATE_PAUSED:
            self._paused_helper()
        elif self._state == STATE_CONTINUE:
            self._continue_helper()
        elif self._state == STATE_COMPLETE:
            self._complete_helper()

    def draw(self):
        """
        Draws the game objects to the view.

        Every single thing you want to draw in this game is a GObject. To draw
        a GObject g, simply use the method g.draw(self.view). It is that easy!

        While this class will draw the welcome message, most of the game
        terrain (e.g. logs and lilypads) are attributes of Level. In order to
        draw them, you either need to add getters for these attributes or you
        need to add a draw method to the class Level. We suggest the latter.
        See the example subcontroller.py from lecture.
        """
        # IMPLEMENT ME
        if self._level is not None:
            self._level.draw(self.view)

        if self._pause_bar is not None:
            self._pause_bar.draw(self.view)

        if self._title is not None:
            self._title.draw(self.view)

        if self._text is not None:
            self._text.draw(self.view)

        if self._sound_icon is not None:
            self._sound_icon.draw(self.view)

    # HELPER METHODS FOR THE STATES GO HERE
    def _inactive_helper(self):
        """
        Updates Froggit when the state is STATE_INACTIVE

        This method waits for the player to press 's'. When it is pressed,
        the game is started, the state is set to STATE_LOADING, and the
        title and text are set to None.
        """
        if self.input.is_key_pressed('s') or self.input.is_key_pressed('S'):
            self._state = STATE_LOADING
            self._title = None
            self._text = None

    def _loading_helper(self):
        """
        Updates Froggit when the state is STATE_LOADING

        This method loads the level JSON, creates the level object, adjusts
        the window to match the level, and sets the state to STATE_ACTIVE.
        """
        try:
            data = self.load_json(self._level_name)
            self._level = Level(data,self._lives_left)
            self.width = self._level.getWidth() * GRID_SIZE
            self.height = self._level.getHeight() * GRID_SIZE
            self._level.setScore(self._score)
            self._loading_sound_icon_helper()
            self._state = STATE_ACTIVE
        except Exception as e:
            Logger.info(type(e).__name__+': '+str(e))
            self._state = STATE_INACTIVE
            self._text = GLabel(text='Error Loading\n' + "'" +
                str(self._level_name) + "'",
                font_size=ALLOY_MEDIUM,
                font_name=ALLOY_FONT,
                x=self.width/2,
                y=self.height/2
            )

    def _loading_sound_icon_helper(self):
        """
        Creates the sound icon for when the state is STATE_LOADING
        """
        if self._sound_icon is None:
            self._sound_icon = GImage(source='soundon.png',
                width=GRID_SIZE * 0.8,
                height=GRID_SIZE * 0.8,
                right=self.width - GRID_SIZE*5.5,
                y=self.height - GRID_SIZE/2
            )
        else:
            self._sound_icon.right = self.width - GRID_SIZE * 5.5
            self._sound_icon.y = self.height - GRID_SIZE/2
        self._level.setSoundon(self._sound_on)

    def _active_helper(self,dt):
        """
        Updates Froggit when the state is STATE_ACTIVE

        This method calls the level update with input and dt as parameters
        and checks whether the frog has died. If the frog dies, the method
        checks whether or not the frog has anymore lives left. If the frog
        has anymore lives left the method sets the state to STATE_PAUSED and
        displays a continue message to the user. Otherwise, the method sets
        the state to STATE_COMPLETE.

        Parameter dt: The time in seconds since last update
        Precondition: dt is a number (int or float)
        """
        assert isinstance(dt,int) or isinstance(dt,float), 'dt is not a number'
        self._score += dt
        self._level.setScore(self._score)
        frog_state = self._level.update(self.input,dt)
        self._fly_active_helper()
        if frog_state == 'dead':
            self._level.kill_frog()
            has_lives = self._level.lives_checker()
            if has_lives:
                self._has_lives_active_helper()
            else:
                self._no_lives_active_helper()
        elif frog_state == 'exited':
            if self._level.all_exits_occupied():
                nextwave = self._level.getNextwave()
                if nextwave is None:
                    self._win_active_helper()
                else:
                    self._lives_left = self._level.getLives()
                    self._level_name = nextwave
                    self._next_level_active_helper()
            else:
                self._has_lives_active_helper()

    def _fly_active_helper(self):
        """
        Updates the amount of time reduction for Froggit

        This method gets the amount of time reduction from the current level
        and then reduces the score.
        """
        time_reduction = self._level.getTimeReduction()
        if time_reduction != 0:
            self._score -= time_reduction
            if self._score < 0:
                self._score = 0.0
            self._level.setScore(self._score)

    def _has_lives_active_helper(self):
        """
        Updates Froggit when the state is STATE_ACTIVE and the frog has lives.

        This method sets the state to STATE_PAUSED and displays a continue
        message to the user.
        """
        self._state = STATE_PAUSED
        self._pause_mode = 'life_lost'
        self._text = GLabel(text="Press 'c' to Continue",
            font_size=ALLOY_SMALL,
            font_name=ALLOY_FONT,
            linecolor=[1.0,1.0,1.0,1.0],
            x=self.width/2,
            y=(self._level.getHeight()//2 - 0.5) * GRID_SIZE
        )
        self._pause_bar = GRectangle(x=self.width/2,
            y=(self._level.getHeight()//2 - 0.5) * GRID_SIZE,
            width=self.width,
            height=GRID_SIZE,
            fillcolor=[0.0,0.45,0.04,1.0],
        )

    def _no_lives_active_helper(self):
        """
        Updates Froggit when the state is STATE_ACTIVE and the frog has no lives

        This method sets the state to STATE_COMPLETE and displays a 'You Lose'
        message to the user and a message to restart the game
        """
        self._state = STATE_COMPLETE
        self._title = GLabel(text="You Lose!",
            font_size=ALLOY_SMALL,
            font_name=ALLOY_FONT,
            linecolor=[1.0,1.0,1.0,1.0],
            x=self.width/2,
            y=(self._level.getHeight()//2 + 0.5) * GRID_SIZE
        )
        self._text = GLabel(text="Press 'r' to restart",
            font_size=ALLOY_SMALL,
            font_name=ALLOY_FONT,
            linecolor=[1.0,1.0,1.0,1.0],
            x=self.width/2,
            y=(self._level.getHeight()//2 - 0.5) * GRID_SIZE
        )
        self._pause_bar = GRectangle(x=self.width/2,
            y=(self._level.getHeight()//2) * GRID_SIZE,
            width=self.width,
            height=2*GRID_SIZE,
            fillcolor=[0.0,0.45,0.04,1.0],
        )

    def _win_active_helper(self):
        """
        Updates Froggit when the state is STATE_ACTIVE and all exits are
        occupied

        This method sets the state to STATE_COMPLETE and displays a 'You Win'
        message to the user and a message to restart the game
        """
        self._state = STATE_COMPLETE
        self._title = GLabel(text="You Win!",
            font_size=ALLOY_SMALL,
            font_name=ALLOY_FONT,
            linecolor=[1.0,1.0,1.0,1.0],
            x=self.width/2,
            y=(self._level.getHeight()//2 + 0.5) * GRID_SIZE
        )
        self._text = GLabel(text="Press 'r' to restart",
            font_size=ALLOY_SMALL,
            font_name=ALLOY_FONT,
            linecolor=[1.0,1.0,1.0,1.0],
            x=self.width/2,
            y=(self._level.getHeight()//2 - 0.5) * GRID_SIZE
        )
        self._pause_bar = GRectangle(x=self.width/2,
            y=(self._level.getHeight()//2) * GRID_SIZE,
            width=self.width,
            height=2*GRID_SIZE,
            fillcolor=[0.0,0.45,0.04,1.0],
        )

    def _next_level_active_helper(self):
        """
        Updates Froggit when state is STATE_ACTIVE and user is moving onto next
        level

        This method freezes the level and displays a message to the user to
        press c to continue on to the next level.
        """
        self._state = STATE_PAUSED
        self._pause_mode = 'next_level'
        self._text = GLabel(text="Level Complete!\nPress 'c' for next level",
            font_size=ALLOY_SMALL,
            font_name=ALLOY_FONT,
            linecolor=[1.0,1.0,1.0,1.0],
            x=self.width/2,
            y=(self._level.getHeight()//2) * GRID_SIZE
        )
        self._pause_bar = GRectangle(x=self.width/2,
            y=(self._level.getHeight()//2) * GRID_SIZE,
            width=self.width,
            height=2*GRID_SIZE,
            fillcolor=[0.0,0.45,0.04,1.0]
        )

    def _paused_helper(self):
        """
        Updates Froggit when the state is STATE_PAUSED

        This method freezes the level and waits for the player to press 'c'.
        When it is pressed, the method sets the state to STATE_CONTINUE.
        """
        if self.input.is_key_pressed('c') or self.input.is_key_pressed('C'):
            if self._pause_mode == 'next_level':
                self._state = STATE_LOADING
            else:
                self._state = STATE_CONTINUE
            self._text = None
            self._pause_bar = None
            self._pause_mode = None

    def _continue_helper(self):
        """
        Updates Froggit when the state is STATE_CONTINUE

        This method restores the frog to its starting position and sets the
        state to STATE_ACTIVE.
        """
        self._level.reset_frog()
        self._state = STATE_ACTIVE

    def _complete_helper(self):
        """
        Updates Froggit when the state is STATE_COMPLETE

        This method checks if the user presses 'r'. If so, the method sets the
        state to STATE_LOADING.
        """
        if self.input.is_key_pressed('r') or self.input.is_key_pressed('R'):
            self._state = STATE_LOADING
            self._title = None
            self._text = None
            self._pause_bar = None
            self._level_name = DEFAULT_LEVEL
            self._lives_left = FROG_LIVES
            self._score = 0.0

    def _toggle_sound_helper(self):
        """
        Toggles the sound if the user presses 'o'
        """
        try:
            if self.input.is_key_pressed('o') or self.input.is_key_pressed('O'):
                self._sound_on = not self._sound_on
                if self._level is not None:
                    self._level.setSoundon(self._sound_on)
                if self._sound_on:
                    self._sound_icon.source = 'soundon.png'
                    self._sound_icon.width = GRID_SIZE * 0.8
                    self._sound_icon.height = GRID_SIZE * 0.8
                else:
                    self._sound_icon.source = 'soundoff.png'
                    self._sound_icon.width = GRID_SIZE * 0.7
                    self._sound_icon.height = GRID_SIZE * 0.7
        except:
            pass
