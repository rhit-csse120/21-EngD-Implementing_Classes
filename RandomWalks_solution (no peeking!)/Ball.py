"""
Ball class for the Random Walks project.

A Ball object needs to have:
  -- the GUI object onto whose Canvas it will draw
  -- its initial x and y position (defaults 300 and 300)
  -- its color (default "blue")
  -- its radius (default 30), and
  -- its maximum speed (in both the x and y directions) (default 5).
A Ball object can:
  -- draw itself at its current position
  -- move itself to a new position, using its speed
       (which is dynamically computed randomly per its max_speed)
  -- loop (that is, repeatedly do the above inside its own thread)
  -- start its loop after a given delay
       (to give time for the  mainloop  to start and make the window appear)

Authors: David Mutchler, his colleagues at Rose-Hulman,
         and PUT_YOUR_NAME_HERE.
"""  # TODO: 8a. PUT YOUR NAME IN THE ABOVE LINE.

"""
Academic Integrity: I got help on this module from:
         PUT_HERE_THE_NAMES_OF_PEOPLE_WHO_HELPED_YOU_ON_THIS_MODULE_(IF_ANY).
"""  # TODO: If you got help from anyone on this module, list their names here."""

# TODO: 8. Implement a Ball class per the doc-comment above.

# TODO: 8b. Import the GUI module.
import GUI
import random


# TODO: 8c. Implement the Ball class with an empty __init__ module
#   that takes a Gui object that contains the Canvas onto which
#   the Ball object will be drawn. It takes optional arguments
#   as specified in the doc-string above.
class Ball:
    def __init__(
        self, gui: GUI.Gui, x=300, y=300, color="blue", radius=30, max_speed=5
    ):
        # TODO: 8d. Store the arguments as instance variables.
        self.gui = gui
        self.x = x
        self.y = y
        self.color = color
        self.radius = radius
        self.max_speed = max_speed

        self.interval_ms = 20

    # TODO: 8e. Make stubs for the draw, move, loop, and
    #   start_loop methods.  Implement those methods
    #   in that order (** see remaining _TODOs_ **).
    #   ** Test as you go by adding calls to main as needed. **

    # TODO: 8f. Implement the  draw  method.
    #   It should draw the ball per its characteristics.
    #   Do so by asking the Gui object to have its Canvas
    #   draw a circle with the relevant characteristics.
    #   To do so, add a  draw_circle  method to the Gui class.
    #   It is OK that  draw_circle  will create a new circle
    #   that is never erased. (We want the "slinky" visual effect).

    # TODO: 8g. Implement the  move  method.
    #   It should move the ball an amount that is a random
    #   floating-point number in the range (-max_speed, max_speed).

    # TODO: 8h. Implement the  loop  and  start_loop  methods.
    #   Loop should repeatedly tell the Ball object to:
    #     -- draw
    #     -- move
    #   at intervals set by an instance variable
    #   that is initialized to 20 milliseconds.
    #   Start_loop should take a parameter for how many
    #   milliseconds to wait before starting.
    #   (Use the   after  tkinter method to handle the threading.)

    def draw(self):
        self.gui.draw_circle(self.x, self.y, self.color, self.radius)

    def move(self):
        direction = random.choice((-1, 1))
        self.x = self.x + (random.random() * self.max_speed * direction)
        self.y = self.y + (random.random() * self.max_speed * direction)

    def loop(self):
        # print("Looping")
        self.draw()
        self.move()
        self.gui.after(self.interval_ms, self.loop)

    def start_loop(self, ms):
        self.gui.after(ms, self.loop)
