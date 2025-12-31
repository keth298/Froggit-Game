"""
Models module for Froggit

This module contains the model classes for the Frogger game. Anything that you
interact with on the screen is model: the frog, the hedges, the lilypads, and
so on.

The classes provided in this module are sufficient for the core game. You only
need to add classes to this module if you are adding extensions to the game.
And even then, it is not clear that you need new classes. Note how the Pad class
supports both logs and lilypads (because while they look different, they behave
the same). But if you want to add turtles that can submerge underneath the frog
would probably need a custom model to track when the turtles are above water.

You are free to make any changes to these classes if you want. For example, if
you want to animate the frog movement, you might want to change the Frog class
so that it is a subclass of GSprite (which supports animation), instead of the
current class GImage.

If you are unsure about  whether to make a new class or not, please ask on
Ed Discussions. We will answer.

# Ethan Kim ehk79
# 12/10/25
"""
from consts import *
from game2d import *

# PRIMARY RULE: Models are not allowed to access anything in any module other
# than consts.py.  If you need extra information from the game level, then it
# should be a parameter in your method.


class Frog(GSprite): # You are permitted to change the parent class if you wish
    """
    A class representing the frog

    The frog contains the image (or sprite if you are doing animation)
    representing the frog. For a large part of the assignment, you do not need
    to write any code here. You can just rely on the parent class GImage to
    do all the work.

    However, we do need Frog to be its own class. This class will include
    several new attributes, most notably for the code that you will use to
    smoothly move the frog about the screen. For that reason, you will need a
    new initializer to set up the frog attributes.

    Other methods in this class are up to you.  One notable method you might
    want to add is whether the frog is safe. As explained in the instructions,
    a frog is only safe if (1) the frog is at the exit or (2) both the left and
    right side of the frog are both safe on a Pad object (e.g. they collide
    with a Pad).

    If you do any animation, you may want to override the draw method, but that
    is not required.

    NOTE: The attributes x and y in GImage are NOT hidden (they are properties
    and do not need getters/setters). You do not need getters and setters for
    attributes you inherit from GImage. You only need them for new attributes
    that you create.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE
    # Attribute: _grounded: Whether the frog is grounded or in the air
    # Invariant: _grounded is a bool
    #
    # Attribute: _jumping_loc: Where the frog is jumping from
    # Invariant: _jumping_loc is a 2-element tuple (in pixels) or None
    #
    # Attribute: _landing_loc: Where the frog is jumping to
    # Invariant: _landing_loc is a 2-element tuple (in pixels) or None
    #
    # Attribute: _airtime: how long the frog has been in the air
    # Invariant: _airtime is a float >= 0

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    def getGrounded(self):
        """
        Returns whether the frog is grounded.

        This is True only when the frog is not performing a jump and False
        when it is interpolating between the _jumping_loc and _landing_loc.
        """
        return self._grounded

    # INITIALIZER TO SET THE FROG ATTRIBUTES
    def __init__(self,x,y):
        """
        Initializes a frog at (x,y)

        Parameter x: x is the grid column index for the frog's starting position
        Precondition: x is an int >= 0

        Parameter y: y is the grid row index for the frog's starting position
        Precondition: y is an int >= 0
        """
        assert isinstance(x,int) and x>= 0, 'x must be an int >= 0'
        assert isinstance(y,int) and y>= 0, 'y must be an int >= 0'

        pixel_x = x * GRID_SIZE + GRID_SIZE / 2
        pixel_y = y * GRID_SIZE + GRID_SIZE / 2

        super().__init__(x=pixel_x,y=pixel_y,source=FROG_SPRITE,format=(1,5))

        self.angle = FROG_NORTH

        self._grounded = True
        self._jumping_loc = None
        self._landing_loc = None
        self._airtime = 0
        self.frame = 0

    # ADDITIONAL METHODS (DRAWING, COLLISIONS, MOVEMENT, ETC)
    def start_jump(self,x,y):
        """
        Sets up the frog for a jump but does not move the frog

        This method will chose the current frog position as the beginning of
        the jump, and the position (x,y) as the end of the jump. It will also
        mark the frog as not grounded. It will NOT move the frog.

        Parameter x: The x-coordinate of the landing position in pixels
        Preconditon: x is an int or a float

        Parameter y: The y-coordinate of the landing position in pixels
        Preconditon: y is an int or a float
        """
        assert isinstance(x,int) or isinstance(x,float), 'x must be a number'
        assert isinstance(y,int) or isinstance(y,float), 'y must be a number'

        self._jumping_loc = (self.x,self.y)
        self._landing_loc = (x,y)
        self._grounded = False
        self._airtime = 0.0
        self.frame = 1

    def move_frog(self,dt):
        """
        Moves the frog

        This method takes dt as the number of seconds that have passed since
        the last animation frame. It adds it to _airtime and if _airtime
        exceeds FROG_SPEED, the method places the frog in the landing position,
        marks it as grounded, and resets _jumping_loc and _landing_loc.

        Otherwise, it will interpolate the frog's position between its take-off
        and landing. We define P = _jumping_loc, Q = _landing_loc, and
        t = _airtime / FROG_SPEED (0 <= t <= 1). The new position, R, is
        given by:

        R = (1 - t) * P  + t * Q

        Parameter dt: The number of seconds that have passed since the last
        animation frame.
        preconditon: dt is an int or float and dt >= 0
        """
        assert isinstance(dt,int) or isinstance(dt,float), 'dt must be a number'
        assert dt >= 0, 'dt must be positive'

        self._airtime += dt
        t = self._airtime / FROG_SPEED

        if t >= 1.0:
            (x,y) = self._landing_loc
            self.x = x
            self.y = y

            self._grounded = True
            self._landing_loc = None
            self._jumping_loc = None
            self._airtime = 0.0
            self.frame = 0
        else:
            (x_i,y_i) = self._jumping_loc
            (x_f,y_f) = self._landing_loc
            self.x = (1 - t) * x_i + t * x_f
            self.y = (1 - t) * y_i + t * y_f
            jump_frame = 1 + int(t*4)
            if jump_frame > 4:
                jump_frame = 4
            self.frame = jump_frame


class Pad(GImage):  # You are permitted to change the parent class if you wish
    """
    A class representing something the frog can step on.

    While this class is called Pad, to keep the game simple, we are using this
    class to represent both lilypads and logs. The only difference between the
    two is the image used to display the pad -- and this is defined in the
    level data file.

    For the most part, lilypads and logs are just drawn to the screen. There is
    no need for a lot of custom methods in this class. Indeed, the primary
    reason the class exists is so that we can use isinstance to tell the
    difference between a Pad and Hedge. With that said, you are unlikely to
    need any methods here other than the initializer.

    NOTE: The attributes x and y in GImage are NOT hidden (they are properties
    and do not need getters/setters). You do not need getters and setters for
    attributes you inherit from GImage. You only need them for new attributes
    that you create.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)

    # INITIALIZER TO SET THE ATTRIBUTES
    def __init__(self,lane,col,source):
        """
        Initializes a Pad

        Parameter lane: lane is the grid row index for this Pad
        Precondition: lane is an int >= 0

        Parameter col: col is the grid column index for this Pad
        Precondition: col is a num >= 0

        Parameter source: The image file name for this Pad
        Precondition: source is a str
        """
        assert isinstance(lane,int) and lane >= 0, 'lane must be an int >= 0'
        msg = 'col must be a num >= 0'
        assert (isinstance(col,int) or isinstance(col,float)) and col >= 0, msg
        assert isinstance(source,str), 'source must be a string'

        pixel_x = col  * GRID_SIZE + GRID_SIZE/2
        pixel_y = lane * GRID_SIZE + GRID_SIZE/2

        super().__init__(x=pixel_x, y=pixel_y, source=source)

    # ADDITIONAL METHODS AS NEEDED


class Hedge(GImage):  # You are permitted to change the parent class if you wish
    """
    A class representing terrain that blocks the frog.

    A hedge blocks frog movement. It does not kill the frog, like drowning does.
    But it does prevent the frog from moving in a certain direction. When
    combined with strong currents, this can create some interesting challenges.

    While it is not required, you may want to write code in this class to
    determine whether a hedge blocks the frog. Note that, to block a frog, we
    only require that one side (not both) of the frog overlap with this hedge.

    NOTE: The attributes x and y in GImage are NOT hidden (they are properties
    and do not need getters/setters). You do not need getters and setters for
    attributes you inherit from GImage. You only need them for new attributes
    that you create.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)

    # INITIALIZER TO SET THE ATTRIBUTES
    def __init__(self,lane,col,source):
        """
        Initializes a hedge

        Parameter lane: lane is the grid row index for this hedge
        Precondition: lane is an int >= 0

        Parameter col: col is the grid column index for this hedge
        Precondition: col is a num >= 0

        Parameter source: The image file name for this hedge
        Precondition: source is a str
        """
        assert isinstance(lane,int) and lane >= 0, 'lane must be an int >= 0'
        msg = 'col must be a num >= 0'
        assert (isinstance(col,int) or isinstance(col,float)) and col >= 0, msg
        assert isinstance(source,str), 'source must be a string'

        pixel_x = col  * GRID_SIZE + GRID_SIZE/2
        pixel_y = lane * GRID_SIZE + GRID_SIZE/2

        super().__init__(x=pixel_x, y=pixel_y, source=source)

    # ADDITIONAL METHODS (e.g. COLLISIONS) AS NEEDED


class Exit(GImage):  # You are permitted to change the parent class if you wish
    """
    A class representing one of the required exits.

    An exit is similar to a Pad object in that a frog can safely step on it.
    However, when a frog steps on an exit, it stops there. And the game moves
    to the next frog. An exit can only have one frog on it, and the game is won
    when all exits have a frog.

    If an exit already contains a frog, then it acts as a hedge, blocking any
    other frog from moving through it. Because the behavior of the exit depends
    on whether or not it has a frog, you are definitely going to want to add a
    new attribute to track that. You also want to override the draw method to
    show a frog at the exit if it is occupied.

    NOTE: The attributes x and y in GImage are NOT hidden (they are properties
    and do not need getters/setters). You do not need getters and setters for
    attributes you inherit from GImage. You only need them for new attributes
    that you create.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE
    # Attribute _occupied: Whether or not an exit is occupied or not
    # Invariant: _occupied is a bool

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    def getOccupied(self):
        """
        Returns whether or not the exit is occupied
        """
        return self._occupied

    def setOccupied(self, value):
        """
        Sets whether or not the exit is occupied

        Paramter value: The new state of the exit
        Preconditon: value is a bool
        """
        assert isinstance(value,bool), 'value is not a bool'
        self._occupied = value

    # INITIALIZER TO SET THE ATTRIBUTES
    def __init__(self,lane,col,source):
        """
        Initializes an exit

        Parameter lane: lane is the grid row index for this exit
        Precondition: lane is an int >= 0

        Parameter col: col is the grid column index for this exit
        Precondition: col is a num >= 0

        Parameter source: The image file name for this exit
        Precondition: source is a str
        """
        assert isinstance(lane,int) and lane >= 0, 'lane must be an int >= 0'
        msg = 'col must be a num >= 0'
        assert (isinstance(col,int) or isinstance(col,float)) and col >= 0, msg
        assert isinstance(source,str), 'source must be a string'

        pixel_x = col  * GRID_SIZE + GRID_SIZE/2
        pixel_y = lane * GRID_SIZE + GRID_SIZE/2

        super().__init__(x=pixel_x, y=pixel_y, source=source)

        self._occupied = False

    # ADDITIONAL METHODS (DRAWING, COLLISIONS, ETC)
    def draw(self,view):
        """
        Draws the Exit

        If the Exit is occupied, the exit will be drawn with a blue frog on
        top of it. If not, the Exit is drawn normally.
        """
        super().draw(view)

        if self._occupied:
            blue_frog = GImage(x=self.x,y=self.y,width=self.width,
                height=self.height,
                source=FROG_SAFE
            )
            blue_frog.draw(view)

# IF YOU NEED ADDITIONAL MODEL CLASSES, THEY GO HERE


class Fly(GImage):
    """
    A class representing a fly that the frog can collect

    The fly sets on top of a pad object and can be collected for a time bonus.
    More specifically, when collected, the time is reduced by 10.0 seconds.
    """
    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)

    # INITIALIZER TO SET THE ATTRIBUTES
    def __init__(self,lane,col,source):
        """
        Initializes a Fly

        Parameter lane: lane is the grid row index for this exit
        Precondition: lane is an int >= 0

        Parameter col: col is the grid column index for this exit
        Precondition: col is a num >= 0

        Parameter source: The image file name for this exit
        Precondition: source is a str
        """
        assert isinstance(lane,int) and lane >= 0, 'lane must be an int >= 0'
        msg = 'col must be a num >= 0'
        assert (isinstance(col,int) or isinstance(col,float)) and col >= 0, msg
        assert isinstance(source,str), 'source must be a string'

        pixel_x = col  * GRID_SIZE + GRID_SIZE/2
        pixel_y = lane * GRID_SIZE + GRID_SIZE/2

        super().__init__(x=pixel_x, y=pixel_y, source=source)

    # ADDITIONAL METHODS (DRAWING, COLLISIONS, ETC)
